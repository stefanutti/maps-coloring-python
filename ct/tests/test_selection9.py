"""Structural and Tait-colouring properties of the iterative S9 strategy."""
import csv
from dataclasses import replace
from itertools import combinations
import json
from pathlib import Path
from random import Random
from shlex import split
import subprocess
import sys

import networkx as nx
import pytest


CT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CT))

from ct_graph_utils import faces_by_vertices
from converters.ct_create_random_maps_from_2v import PlanarGraphGenerator
from even_face_wave import Candidate, InvalidMove, WaveState, _candidates, _try_move, reduce_to_theta, validate


def embedding(graph):
    return [list(zip(face, face[1:] + face[:1])) for face in faces_by_vertices(graph)]


THETA = [[(0, 1), (1, 0)] for _ in range(3)]
DIGONS = [[(0, 1), (1, 0)], [(2, 3), (3, 2)],
          [(0, 1), (1, 3), (3, 2), (2, 0)], [(1, 0), (0, 2), (2, 3), (3, 1)]]
# Plane embedding of the G12 example in WordPress post 3628.
G12 = [(10, 11, 0, 1), (0, 11, 3, 5, 7, 8, 6, 2), (0, 2, 1), (1, 2, 6, 9, 7, 5, 4, 10),
       (3, 11, 10, 4), (3, 4, 5), (6, 8, 9), (7, 9, 8)]


def test_theta_retains_three_independent_parallel_edge_ids():
    result = reduce_to_theta(THETA)

    assert result.status == 'SUCCESS' and not result.moves
    assert len(result.final.edges) == 3
    assert len({edge_id for edge_id, _, _ in result.final.edges}) == 3
    assert {dart for face in result.final.g_faces for dart in face} == {-3, -2, -1, 1, 2, 3}


@pytest.mark.parametrize('graph, first_f2_vertices', [
    (nx.tetrahedral_graph(), None),
    (nx.cubical_graph(), 2),
    (nx.dodecahedral_graph(), 2),
])
def test_small_polyhedra_follow_one_reversible_sequence(graph, first_f2_vertices):
    result = reduce_to_theta(embedding(graph))
    repeated = reduce_to_theta(embedding(graph))

    assert result.status == 'SUCCESS' and result.final.is_theta
    assert result.moves and result.moves == repeated.moves
    assert result.first_wave_f2_vertices == first_f2_vertices
    state = result.final
    for move in reversed(result.moves):
        validate(state)
        assert state == move.after
        assert state.vertex_count == move.before.vertex_count - len(move.vertices)
        if state.wave is not None:
            assert len(state.g_faces[state.wave]) % 2 == 0
        state = move.undo(state)
    assert state == result.initial


def test_digon_normalization_replaces_the_whole_path_even_with_parallel_edges():
    initial = WaveState.from_faces(DIGONS)
    result = reduce_to_theta(DIGONS)

    assert result.status == 'SUCCESS'
    (move,) = result.moves
    assert move.kind == 'digon'
    assert len(move.selected) == 1 and len(move.removed_edges) == 4
    assert len(move.created) == 1 and len(move.created[0][1]) == 3
    assert move.undo(result.final) == initial


@pytest.mark.parametrize('faces, vertices, indexed_faces', [
    (DIGONS, 4, []),
    ([list(zip(face, face[1:] + face[:1])) for face in G12], 12, [8, 7, 4]),
])
def test_s9_indexes_only_states_that_need_dual_checks(monkeypatch, faces, vertices, indexed_faces):
    import even_face_wave

    checks = []
    index_builds = []
    topology = even_face_wave._topology
    face_adjacency = even_face_wave._FaceAdjacency

    def count_topology(adjacency):
        checks.append(len(adjacency))
        return topology(adjacency)

    def count_index(faces):
        index_builds.append(len(faces))
        return face_adjacency(faces)

    monkeypatch.setattr(even_face_wave, '_topology', count_topology)
    monkeypatch.setattr(even_face_wave, '_FaceAdjacency', count_index)
    result = reduce_to_theta(faces)

    assert result.status == 'SUCCESS' and checks == [vertices]
    assert index_builds == indexed_faces
    validate(result.final)


def test_s9_article_example_does_not_count_the_terminal_merger_as_a_restart():
    faces = [list(zip(face, face[1:] + face[:1])) for face in G12]
    result = reduce_to_theta(faces)

    assert result.event == 'THETA_REACHED'
    assert [result.initial.vertex_count, *(move.after.vertex_count for move in result.moves)] == [12, 10, 6, 4, 2]
    start, double, digon, finish = result.moves
    assert start.kind == 'start' and len(start.after.g_faces[start.after.wave]) == 4
    assert double.kind == 'double' and len(double.after.g_faces[double.after.wave]) == 2
    assert digon.event == 'WAVE_ENDED_F2' and digon.after.wave is None
    assert finish.kind == 'start' and finish.after.is_theta
    assert result.wave_restarts == 0
    assert result.first_wave_restart_vertices is None
    assert result.first_wave_f2_vertices == 6
    assert reduce_to_theta(faces, max_states=3).first_wave_f2_vertices == 6

    interrupted = reduce_to_theta(faces, max_states=4)
    assert interrupted.status == 'UNKNOWN' and interrupted.moves[-1].event == 'WAVE_ENDED_F2'
    assert interrupted.wave_restarts == 0
    assert interrupted.first_wave_restart_vertices is None


def test_s9_restores_digon_colors_using_the_replacement_edge():
    from even_face_wave_tait import reconstruct_tait

    result = reduce_to_theta(DIGONS)
    (move,) = result.moves
    reconstruction = reconstruct_tait(result)

    assert reconstruction['status'] == 'SUCCESS' and reconstruction['restored_digons'] == 1
    assert reconstruction['next_move'] is None
    (replacement, path), = move.created
    colors = dict(reconstruction['edge_colors'])
    expected_external_color = ('red', 'green', 'blue')[next(
        i for i, edge in enumerate(result.final.edges) if edge == replacement)]
    assert colors[abs(path[0])] == colors[abs(path[2])] == expected_external_color
    assert {colors[move.selected[0]], colors[abs(path[1])]} == {'red', 'green', 'blue'} - {expected_external_color}
    for vertex in result.initial.graph():
        assert {colors[edge[0]] for edge in result.initial.edges if vertex in edge[1:]} == {'red', 'green', 'blue'}


def cube_merger(splits, selected):
    graph = nx.Graph((v, v ^ bit) for v in range(8) for bit in (1, 2, 4))
    for u, v, mark in splits:
        graph.remove_edge(u, v)
        graph.add_edges_from(((u, mark), (mark, v)))
    graph.add_edges_from(selected)
    state = WaveState.from_faces(embedding(graph))
    selected_ids = {key for key, u, v in state.edges if (u, v) in selected or (v, u) in selected}
    face_index, face = next((i, face) for i, face in enumerate(state.g_faces)
                            if selected_ids <= set(map(abs, face)))
    kind = 'start'
    if len(selected) == 2:
        kind = 'double'
        state = replace(state, wave=face_index)
    candidate = Candidate(kind, tuple(dart for dart in face if abs(dart) in selected_ids), face_index)
    move = _try_move(state, candidate, 'restart_wave')
    # Opposite layers have the same red-green cycles with the two colours swapped.
    bottom = {1: 'red', 2: 'green', 4: 'blue'}
    top = {1: 'green', 2: 'red', 4: 'blue'}
    colors = {key: (top if u & 4 else bottom)[u ^ v] for key, u, v in move.after.edges}
    return move, colors


def assert_tait_coloring(state, colors):
    assert set(colors) == {key for key, _, _ in state.edges}
    for vertex in state.graph():
        assert {colors[key] for key, u, v in state.edges if vertex in (u, v)} == {'red', 'green', 'blue'}


def test_s9_switches_a_whole_cycle_to_lift_a_quadrilateral():
    from even_face_wave_tait import restore_merger_colors

    move, colors = cube_merger([(0, 1, 8), (4, 5, 9)], [(8, 9)])
    original = colors.copy()
    lifted = restore_merger_colors(move, colors)

    assert_tait_coloring(move.before, lifted)
    assert colors == original


def test_s9_factors_two_triangles_when_three_colours_are_marked():
    from even_face_wave_tait import restore_merger_colors

    move, colors = cube_merger([(0, 1, 8), (1, 5, 9), (5, 4, 10), (4, 0, 11)], [(8, 9), (10, 11)])
    assert len(move.before.g_faces[move.face]) == 6
    assert {colors[key] for (key, _, _), _ in move.created} == {'red', 'green', 'blue'}
    lifted = restore_merger_colors(move, colors)

    assert_tait_coloring(move.before, lifted)


def seeded_faces(faces, seed, monkeypatch):
    monkeypatch.setattr('converters.ct_create_random_maps_from_2v.random.randint', Random(seed).randint)
    return PlanarGraphGenerator().generate(faces)


def test_s9_applies_non_opposite_double_as_one_atomic_move(monkeypatch):
    result = reduce_to_theta(seeded_faces(8, 9, monkeypatch))

    (move,) = [operation for operation in result.moves if operation.kind == 'double']
    wave = tuple(map(abs, move.before.g_faces[move.before.wave]))
    first, second = map(wave.index, move.selected)
    assert len(wave) == 6 and abs(first - second) == 2
    assert move.before.vertex_count - move.after.vertex_count == 4
    assert len(move.after.g_faces[move.after.wave]) % 2 == 0
    assert result.status == 'SUCCESS'


def test_s9_rejects_an_edge_in_a_two_edge_cut():
    graph = nx.disjoint_union(nx.complete_graph(4), nx.complete_graph(4))
    graph.remove_edges_from([(0, 1), (4, 5)])
    graph.add_edges_from([(0, 4), (1, 5)])
    initial = WaveState.from_faces(embedding(graph))
    edge_id = next(key for key, u, v in initial.edges if {u, v} == {0, 4})
    candidate = next(c for c in _candidates(initial) if c.darts == (edge_id,))

    with pytest.raises(InvalidMove, match='cut_creates_bridge'):
        _try_move(initial, candidate, 'restart_wave')
    assert initial == WaveState.from_faces(embedding(graph))


def test_s9_rejects_two_edges_in_a_three_edge_cut(monkeypatch):
    result = reduce_to_theta(seeded_faces(10, 80, monkeypatch))
    step, candidate, reason = next(record for record in result.rejected if record[1].darts == (27, -23))

    assert candidate.kind == 'double' and reason == 'cut_creates_bridge'
    before = result.moves[step].before
    edges = [edge for edge in before.edges if edge[0] in map(abs, candidate.darts)]
    assert len(edges) == 2
    for key, u, v in edges:
        single = before.graph()
        single.remove_edge(u, v, key=key)
        assert nx.is_connected(single) and not list(nx.bridges(single))
    pair = before.graph()
    for key, u, v in edges:
        pair.remove_edge(u, v, key=key)
    assert nx.is_connected(pair) and list(nx.bridges(pair))
    assert result.moves[step].selected != tuple(map(abs, candidate.darts))


def test_s9_wave_modes_differ_when_normalization_removes_the_wave(monkeypatch):
    faces = seeded_faces(8, 18, monkeypatch)
    strict = reduce_to_theta(faces, wave_mode='strict_wave')
    restart = reduce_to_theta(faces, wave_mode='restart_wave')

    assert strict.status == 'STALLED' and strict.reason == 'wave_eliminated'
    interrupted = restart.moves[len(strict.moves)]
    assert interrupted.before == strict.final
    assert interrupted.restart and interrupted.after.wave is None
    assert restart.moves[len(strict.moves) + 1].kind == 'start'
    assert restart.status == 'SUCCESS'
    assert restart.wave_restarts == 1
    assert restart.first_wave_restart_vertices == 4
    assert restart.first_wave_f2_vertices == strict.first_wave_f2_vertices == 8


@pytest.mark.parametrize('limits, reason', [({'max_states': 1}, 'state_limit'),
                                          ({'max_seconds': 1e-12}, 'time_limit'),
                                          ({'max_memory_mb': 1e-12}, 'memory_limit')])
def test_s9_limits_report_unknown(limits, reason):
    result = reduce_to_theta(embedding(nx.cubical_graph()), **limits)

    assert result.status == 'UNKNOWN' and result.reason == reason
    assert result.initial == result.final and not result.moves


def test_s9_does_not_count_filtered_candidates_after_the_deadline(monkeypatch):
    import even_face_wave

    faces = seeded_faces(10, 0, monkeypatch)
    real_digon_faces = even_face_wave._digon_faces
    states = 0
    elapsed = 0

    def find_digons(faces):
        nonlocal states, elapsed
        states += 1
        if states == 5:
            elapsed = 6
        return real_digon_faces(faces)

    monkeypatch.setattr(even_face_wave, '_digon_faces', find_digons)
    monkeypatch.setattr(even_face_wave, 'monotonic', lambda: elapsed)
    result = reduce_to_theta(faces, max_seconds=5)

    assert (result.status, result.reason, len(result.moves)) == ('UNKNOWN', 'time_limit', 4)
    assert not result.rejected and not result.filtered_rejections


def test_s9_cli_exports_the_structural_trace(tmp_path, monkeypatch):
    source = tmp_path / 'input.planar'
    source.write_text(json.dumps(seeded_faces(8, 9, monkeypatch)) + '\n')
    result = subprocess.run([sys.executable, str(CT / '4ct.py'), '-s9', '-p', str(source), '-o', 'wave'],
                            cwd=tmp_path, text=True, capture_output=True, timeout=30)

    assert result.returncode == 0, result.stdout + result.stderr
    assert 'function calls' not in result.stdout
    assert 'wave restarts=0, first wave F2 at 2 vertices (Theta)' in result.stdout
    assert 'first restart left' not in result.stdout
    report_text = (tmp_path / 'wave.report.json').read_text().strip()
    report = json.loads(report_text)
    assert report['status'] == 'SUCCESS' and report['event'] == 'THETA_REACHED'
    assert report['wave_restarts'] == 0
    assert report['reconstruction'] == 'SUCCESS'
    assert report['reconstruction_details']['restored_moves'] == 4
    assert report['reconstruction_details']['restored_digons'] == 1
    assert report['reconstruction_details']['next_move'] is None
    assert report['trace_version'] == 2
    assert 'states' not in report
    assert report['moves'][1]['kind'] == 'double'
    faces = report['initial_state']['faces'][:]
    edges = {edge[0]: edge for edge in report['initial_state']['edges']}
    expected = reduce_to_theta(json.loads(source.read_text()))
    assert len(report['moves']) == len(expected.moves)
    for data, move in zip(report['moves'], expected.moves):
        for index, face in reversed(data['removed_faces']):
            assert faces.pop(index) == face
        for index, face in data['added_faces']:
            faces.insert(index, face)
        for edge in data['removed_edges']:
            assert edges.pop(edge[0]) == edge
        for edge, _ in data['created_edges']:
            edges[edge[0]] = edge
        assert faces == list(map(list, move.after.g_faces))
        assert list(edges.values()) == list(map(list, move.after.edges))
        assert data['wave_after'] == move.after.wave
    for data in reversed(report['moves']):
        for index, face in reversed(data['added_faces']):
            assert faces.pop(index) == face
        for index, face in data['removed_faces']:
            faces.insert(index, face)
        for edge, _ in data['created_edges']:
            assert edges.pop(edge[0]) == edge
        for edge in data['removed_edges']:
            edges[edge[0]] = edge
    assert faces == report['initial_state']['faces']
    assert sorted(edges.values()) == report['initial_state']['edges']
    assert report_text in (tmp_path / 'wave.trace.html').read_text()
    with (tmp_path / 'wave.trace.csv').open() as stream:
        assert [row['kind'] for row in csv.DictReader(stream)] == ['start', 'double', 'single', 'digon']
    assert (tmp_path / 'wave.reduced.dot').read_text().count(' -- ') == 3


def test_s9_aggregates_filtered_singles_and_can_export_full_rejections(tmp_path, monkeypatch):
    source = tmp_path / 'repeated-neighbour.planar'
    source.write_text(json.dumps(seeded_faces(10, 0, monkeypatch)) + '\n')
    command = [sys.executable, str(CT / '4ct.py'), '-s9', '-p', str(source)]
    compact_run = subprocess.run([*command, '-o', 'compact'], cwd=tmp_path,
                                 text=True, capture_output=True, timeout=30)
    assert compact_run.returncode == 0, compact_run.stdout + compact_run.stderr
    compact = json.loads((tmp_path / 'compact.report.json').read_text())
    assert compact['rejected'] == []
    assert compact['filtered_rejections'] == [
        {'step': 4, 'kind': 'single', 'reason': 'cut_creates_bridge', 'count': 2},
    ]
    assert compact['rejected_count'] == 2
    assert compact['rejected_by_reason'] == {'cut_creates_bridge': 2}

    full_run = subprocess.run([*command, '-o', 'full', '--s9-full-rejections'], cwd=tmp_path,
                              text=True, capture_output=True, timeout=30)
    assert full_run.returncode == 0, full_run.stdout + full_run.stderr
    full = json.loads((tmp_path / 'full.report.json').read_text())
    assert full['status'] == compact['status'] == 'SUCCESS'
    assert full['moves'] == compact['moves']
    assert full['rejected_count'] == compact['rejected_count']
    assert full['rejected_by_reason'] == compact['rejected_by_reason']
    assert full['filtered_rejections'] == []
    assert [(event['step'], event['edges']) for event in full['rejected']] == [(4, [29]), (4, [13])]
    with (tmp_path / 'compact.trace.csv').open() as stream:
        summaries = [row for row in csv.DictReader(stream) if row['outcome'] == 'rejected_summary']
    assert len(summaries) == 1
    assert json.loads(summaries[0]['details']) == compact['filtered_rejections'][0]


def test_s9_cli_colours_the_original_worked_example(tmp_path):
    source = tmp_path / 'g12.planar'
    batch = tmp_path / 'maps.jsonl'
    faces = [list(zip(face, face[1:] + face[:1])) for face in G12]
    source.write_text(json.dumps(faces) + '\n')
    run = subprocess.run([sys.executable, str(CT / '4ct.py'), '-s9', '-p', str(source),
                          '-o', 'wave', '-o2', str(batch)],
                         cwd=tmp_path, text=True, capture_output=True, timeout=30)

    assert run.returncode == 0, run.stdout + run.stderr
    assert 'wave restarts=0, first wave F2 at 6 vertices' in run.stdout
    assert 'first restart left' not in run.stdout
    report = json.loads((tmp_path / 'wave.report.json').read_text())
    assert report['status'] == report['reconstruction'] == 'SUCCESS'
    assert report['wave_restarts'] == 0
    details = report['reconstruction_details']
    assert details['restored_moves'] == 4 and details['restored_digons'] == 1
    assert details['next_move'] is None

    edge_colors = dict(details['edge_colors'])
    initial_edges = report['initial_state']['edges']
    assert len(edge_colors) == len(initial_edges) == 18
    for vertex in range(12):
        assert {edge_colors[key] for key, u, v in initial_edges if vertex in (u, v)} == {'red', 'green', 'blue'}
    colors_by_endpoints = {frozenset((u, v)): edge_colors[key] for key, u, v in initial_edges}
    exported_faces = json.loads((tmp_path / 'wave.colored.planar').read_text())
    assert exported_faces == [[[u, v, colors_by_endpoints[frozenset((u, v))]] for u, v in face] for face in faces]
    assert json.loads(batch.read_text()) == exported_faces
    assert set(report['colored_outputs']) == {
        'wave.edgelist', 'wave.orig.dot', 'wave.dot', 'wave.colored.planar', str(batch)
    }


def test_s9_reports_a_partial_coloring_on_the_flipped_icosahedron_trace(tmp_path):
    # Dual of the diagonal flip in v4, with the new diagonal selected first.
    north, south = 0, 1
    a, b = list(range(2, 7)), list(range(7, 12))
    triangles = []
    for i in range(5):
        j = (i + 1) % 5
        triangles.extend(({north, a[i], a[j]}, {south, b[i], b[j]},
                          {a[i], a[j], b[i]}, {a[i], b[i - 1], b[i]}))
    triangles = [triangle for triangle in triangles if not {north, a[0]} <= triangle]
    triangles.extend(({a[1], a[4], north}, {a[1], a[4], a[0]}))
    graph = nx.Graph((i, j) for i, j in combinations(range(20), 2) if len(triangles[i] & triangles[j]) == 2)
    faces = embedding(graph)
    first = faces.pop(next(i for i, face in enumerate(faces) if (18, 19) in face))
    position = first.index((18, 19))
    faces.insert(0, first[position:] + first[:position])

    source = tmp_path / 'flipped.planar'
    batch = tmp_path / 'maps.jsonl'
    source.write_text(json.dumps(faces) + '\n')
    run = subprocess.run([sys.executable, str(CT / '4ct.py'), '-s9', '-p', str(source),
                          '-o', 'wave', '-o2', str(batch)],
                         cwd=tmp_path, text=True, capture_output=True, timeout=30)

    assert run.returncode == 0, run.stdout + run.stderr
    report = json.loads((tmp_path / 'wave.report.json').read_text())
    assert report['status'] == 'SUCCESS' and report['reconstruction'] == 'PARTIAL'
    assert report['initial_state']['edges'][0] == [1, 18, 19]
    assert report['moves'][0]['edges'] == [1]
    details = report['reconstruction_details']
    assert details['blocked_reason'] == 'no_two_color_lift'
    assert details['restored_moves'] == len(report['moves']) - details['next_move'] - 1
    stopped = reduce_to_theta(faces).moves[details['next_move']].after
    assert_tait_coloring(stopped, dict(details['edge_colors']))
    assert not (tmp_path / 'wave.colored.planar').exists() and not batch.exists()
    assert report['colored_outputs'] == []


@pytest.mark.parametrize('vertices', [(0, 1), (0, 'right'), (0, '0')])
def test_s9_exports_parallel_colours_by_edge_id(tmp_path, vertices):
    source = tmp_path / 'theta.planar'
    u, v = vertices
    source.write_text(json.dumps([[(u, v), (v, u)] for _ in range(3)]) + '\n')
    run = subprocess.run([sys.executable, str(CT / '4ct.py'), '-s9', '-p', str(source), '-o', 'wave'],
                         cwd=tmp_path, text=True, capture_output=True, timeout=30)

    assert run.returncode == 0, run.stdout + run.stderr
    report = json.loads((tmp_path / 'wave.report.json').read_text())
    colors = dict(report['reconstruction_details']['edge_colors'])
    exported = json.loads((tmp_path / 'wave.colored.planar').read_text())
    assert [[edge[2] for edge in face] for face in exported] == [
        [colors[abs(dart)] for dart in face] for face in report['initial_state']['faces']
    ]
    for extension in ('reduced.dot', 'orig.dot', 'dot'):
        lines = (tmp_path / f'wave.{extension}').read_text().splitlines()
        edges = [split(line.rstrip(';'))[:3] for line in lines if ' -- ' in line]
        assert len(edges) == 3
        assert all(u != v for u, _, v in edges)


def test_s9_exports_shuffled_digons_in_input_order(tmp_path):
    source = tmp_path / 'digons.planar'
    source.write_text(json.dumps(DIGONS) + '\n')
    run = subprocess.run([sys.executable, str(CT / '4ct.py'), '-s9', '-s', '-p', str(source), '-o', 'wave'],
                         cwd=tmp_path, text=True, capture_output=True, timeout=30)

    assert run.returncode == 0, run.stdout + run.stderr
    exported = json.loads((tmp_path / 'wave.colored.planar').read_text())
    assert [[tuple(edge[:2]) for edge in face] for face in exported] == DIGONS


def test_s9_edgelist_preserves_parallel_edges(tmp_path):
    source = tmp_path / 'theta.edgelist'
    source.write_text('0 1\n' * 3)
    result = subprocess.run([sys.executable, str(CT / '4ct.py'), '-s9', '-e', str(source)],
                            cwd=tmp_path, text=True, capture_output=True, timeout=30)

    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads((tmp_path / 'debug/s9.report.json').read_text())
    assert report['status'] == 'SUCCESS' and report['moves'] == []
    assert len(report['initial_state']['edges']) == 3
    replay_faces = json.loads((tmp_path / 'debug/debug.previous_run.planar').read_text())
    assert replay_faces == report['input_faces']


def test_s9_can_enable_profiling_explicitly(tmp_path):
    result = subprocess.run([sys.executable, str(CT / '4ct.py'), '-s9', '-r2', '5', '--profile'],
                            cwd=tmp_path, text=True, capture_output=True, timeout=30)

    assert result.returncode == 0, result.stdout + result.stderr
    assert 'function calls' in result.stdout and 'Ordered by: cumulative time' in result.stdout


def test_s9_reports_progress_before_finishing(monkeypatch, caplog):
    monkeypatch.setattr('even_face_wave.PROGRESS_INTERVAL', 0)
    with caplog.at_level('INFO', logger='even_face_wave'):
        result = reduce_to_theta(embedding(nx.cubical_graph()))

    assert result.status == 'SUCCESS'
    assert any('S9 progress:' in record.message and 'remaining' in record.message for record in caplog.records)


@pytest.mark.parametrize('faces', [DIGONS, embedding(nx.dodecahedral_graph())])
def test_s9_dual_cut_check_matches_simulated_removal(faces):
    from even_face_wave import _FaceAdjacency

    state = WaveState.from_faces(faces)
    cuts = _FaceAdjacency(state.g_faces)
    for size in (1, 2):
        for selected in combinations(state.edges, size):
            graph = state.graph()
            for key, u, v in selected:
                graph.remove_edge(u, v, key=key)
            reason = None
            if not nx.is_connected(graph):
                reason = 'cut_disconnects'
            elif any(nx.bridges(graph)):
                reason = 'cut_creates_bridge'
            assert cuts.rejection(tuple(edge[0] for edge in selected)) == reason
