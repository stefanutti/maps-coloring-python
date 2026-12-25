"""An unavoidable catalogue and splits along short cuts, the S12 strategy."""
from collections import Counter
from itertools import combinations, islice, product
import json
import logging
from pathlib import Path
import random
import shutil
import subprocess
import sys

import networkx as nx
import pytest


CT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CT), str(CT / 'experiments'), str(CT / 'tests')]

import even_face_wave_unavoidable as unavoidable
from certified_waves_study import icosahedral_map, perturb
from ct_graph_utils import is_well_colored
from even_face_wave import WaveState, validate, write_trace
from even_face_wave_certified import reduce_to_theta_certified
from even_face_wave_local import replay
from reducible_configurations import (CATALOGUE, _noncrossing_matchings, large_catalogue, large_patterns, parse_configuration,
                                      patterns, reducibility_levels, walk_boundary)
from reducible_first_study import load_map
from short_cuts import CLOSINGS, SMALLEST_SIDE, close_side, closing_words, find_splitting_cut, normalized, outward_darts
from test_selection10 import MAPS, colorings, embedding
from unavoidable_waves_study import glued, glued_map, random_hole


OPEN_STEP = str(CT / 'examples' / 'planar' / 's11-open-step-192.planar')
SMALL = {'dodecahedron': lambda: embedding(nx.dodecahedral_graph()),
         'isolated pentagons': lambda: icosahedral_map(2, 0),
         'flipped': lambda: icosahedral_map(2, 1, flips=6, seed=2)}


def joined(name, size, seed=0):
    """Join two copies of a map after cutting the same hole, and return its faces, the hole and the joined map."""
    faces, rng = SMALL[name](), random.Random(seed)
    hole, dart = random_hole(faces, size, rng)
    return faces, hole, glued([(faces, hole, dart)] * 2, rng.randrange(size))


def two_sided_map(shift=0):
    """Join two copies of the map where S11 takes an open step. The result has 380 faces and a cut of four edges."""
    return glued([(load_map(OPEN_STEP), {1, 2}, (1, 2))] * 2, shift)


@pytest.fixture
def without(monkeypatch):
    """Leave out a part of the catalogue, so that S12 has to split."""
    def leave_out(small=False):
        monkeypatch.setattr(unavoidable, 'large_catalogue', dict)
        if not small:
            monkeypatch.setattr(unavoidable, 'patterns', dict)
    return leave_out


def solved(faces, stats=None):
    result = unavoidable.reduce_to_theta_unavoidable(faces, stats)
    assert result.final.is_theta and len(result.certificates) == len(result.moves)
    states = list(replay(result.initial, result.moves))
    assert states[-1] == result.final
    for i, move in enumerate(result.moves):
        validate(states[i + 1])
        assert (move.kind == 'split') == (i in result.splits)
    reconstruction = unavoidable.reconstruct_tait_unavoidable(result)
    assert reconstruction['status'] == 'SUCCESS' and reconstruction['restored_moves'] == len(result.moves)
    assert is_well_colored(result.initial.graph(dict(reconstruction['edge_colors'])))
    return result, reconstruction


# ---------------------------------------------------------------- catalogue

def test_the_large_catalogue_lists_new_discs_with_an_even_step():
    assert {ring: len(names) for ring, names in large_catalogue().items()} == {12: 473, 13: 740, 14: 745, 15: 439, 16: 161}
    assert min(large_catalogue()) > max(CATALOGUE)
    for ring, names in large_catalogue().items():
        assert {pattern.configuration for found in large_patterns(ring).values() for pattern in found} == set(names)
        for faces in map(parse_configuration, names):
            assert min(map(len, faces)) >= 5 and len(walk_boundary(faces)[0]) == ring
            assert all(faces[other][(faces[other].index(i) + 1) % len(faces[other])] == face[j - 1]
                       for i, face in enumerate(faces) for j, other in enumerate(face) if other is not None)
            assert sum(face[j] is None and face[j - 1] is None for face in faces for j in range(len(face))) == ring


@pytest.mark.skipif(shutil.which('cc') is None, reason='needs a C compiler')
def test_the_study_checks_the_reducibility_of_a_sample():
    run = subprocess.run([sys.executable, 'experiments/unavoidable_waves_study.py', '--jobs', '2', 'catalogue', '--every', '120'],
                         cwd=CT, capture_output=True, text=True, check=True)

    assert 'configurations by ring {6: 1, 11: 3, 12: 4, 13: 6, 14: 6, 15: 4, 16: 1}' in run.stdout
    assert 'D-reducible: 25 of 25' in run.stdout


@pytest.mark.skipif(shutil.which('cc') is None, reason='needs a C compiler')
def test_the_c_program_agrees_with_the_levels_in_python(tmp_path):
    from unavoidable_waves_study import checker_line
    chosen = [name for ring in (6, 7, 8, 9) for name in CATALOGUE[ring][:5]]
    chosen += ['b---- a----', 'b---c ac--- a---b', 'b---c acd-- a--db bc----']
    subprocess.run(['cc', '-O2', '-o', str(tmp_path / 'check'), str(CT / 'experiments' / 'd_reducibility.c')], check=True)
    output = subprocess.run([str(tmp_path / 'check')], input='\n'.join(checker_line(i, name) for i, name in enumerate(chosen)),
                            capture_output=True, text=True, check=True).stdout.splitlines()

    assert len(output) == len(chosen)
    for name, row in zip(chosen, output):
        found, left = row.split(' left ')
        if left == '0':
            counts = Counter(reducibility_levels(name).values())
            assert [int(size) for size in found.split()[4:]] == [counts[level] for level in range(1, max(counts) + 1)]
        else:
            with pytest.raises(ValueError, match='not D-reducible'):
                reducibility_levels(name)


# ------------------------------------------------------------ cuts and closings

def words_of(size):
    """List the words of a cut: the three colors appear with the same parity."""
    return {normalized(word) for word in product((1, 2, 3), repeat=size) if len({word.count(color) % 2 for color in (1, 2, 3)}) == 1}


def test_words_of_the_closings():
    assert {closing.name: closing_words(4, closing) for closing in CLOSINGS[4]} == {
        'joins 01 23': {(1, 1, 1, 1), (1, 1, 2, 2)}, 'joins 12 30': {(1, 1, 1, 1), (1, 2, 2, 1)},
        'edge 01 23': {(1, 2, 1, 2), (1, 2, 2, 1)}, 'edge 12 30': {(1, 2, 1, 2), (1, 1, 2, 2)}}
    for size, closings in CLOSINGS.items():
        assert set().union(*(closing_words(size, closing) for closing in closings)) == words_of(size)

    def singles(word):
        return {i for i in range(5) if word.count(word[i]) == 1}
    by_name = {closing.name: {frozenset(singles(word)) for word in closing_words(5, closing)} for closing in CLOSINGS[5]}
    assert by_name['pentagon'] == {frozenset({i, (i + 1) % 5}) for i in range(5)}
    assert by_name['vertex 012'] == {frozenset(pair) for pair in combinations(range(3), 2)}
    assert by_name['path 01 2 34'] == {frozenset(pair) for pair in product((0, 1), (3, 4))}


@pytest.mark.parametrize('size, count', [(4, 9), (5, 153)])
def test_every_side_reaches_all_the_words_of_some_closing(size, count):
    # Whatever the chains in the side are, its words are closed under the switches along some planar pairing.
    words = sorted(words_of(size))
    choices = {}
    for word in words:
        choices[word] = []
        for fixed in (1, 2, 3):
            first, second = {1, 2, 3} - {fixed}
            families = []
            for chains in _noncrossing_matchings([i for i in range(size) if word[i] != fixed]):
                reached = set()
                for kept in product((True, False), repeat=len(chains)):
                    switched = {i for chain, still in zip(chains, kept) if not still for i in chain}
                    reached.add(normalized({first: second, second: first}[color] if i in switched else color
                                           for i, color in enumerate(word)))
                families.append(reached)
            choices[word].append(families)
    closed = [chosen for k in range(1, len(words) + 1) for chosen in map(set, combinations(words, k))
              if all(any(family <= chosen for family in families) for word in chosen for families in choices[word])]

    assert len(closed) == count
    start = closing_words(size, CLOSINGS[size][0])
    assert all(any(closing_words(size, closing) <= chosen for closing in CLOSINGS[size]) for chosen in closed if chosen & start)


@pytest.mark.parametrize('name', SMALL)
@pytest.mark.parametrize('size', SMALLEST_SIDE)
def test_the_smallest_splitting_cut_is_found(name, size):
    assert find_splitting_cut(WaveState.from_faces(SMALL[name]())) is None
    for seed in range(6):
        _, _, whole = joined(name, size, seed)
        state = WaveState.from_faces(whole)
        cut, side = find_splitting_cut(state)
        graph = nx.MultiGraph((u, v, edge) for edge, u, v in state.edges if edge not in cut)

        assert len(cut) == size and min(map(len, whole)) >= 5
        assert nx.number_connected_components(graph) == 2 and side in map(set, nx.connected_components(graph))
        assert SMALLEST_SIDE[size] <= len(side) <= state.vertex_count // 2


@pytest.mark.parametrize('name', SMALL)
@pytest.mark.parametrize('size', SMALLEST_SIDE)
def test_a_side_is_closed_with_every_piece(name, size):
    for seed in range(6):
        faces, hole, whole = joined(name, size, seed)
        state = WaveState.from_faces(whole)
        first = frozenset(range(1, state.vertex_count // 2 + 1))
        cut = [edge for edge, u, v in state.edges if (u in first) != (v in first)]
        assert len(cut) == size
        for side in (first, frozenset(range(1, state.vertex_count + 1)) - first):
            shapes = []
            for closing in CLOSINGS[size]:
                # close_side validates the closed map.
                closed, created = close_side(state, side, outward_darts(state, cut, side), closing)
                assert closed.vertex_count == len(side) + len(closing.corners)
                assert [edge for (edge, _, _), _ in created] == list(range(state.next_edge_id, closed.next_edge_id))
                shapes.append(sorted(map(len, closed.g_faces)))
            # Each side is the initial map without the hole, and one of the pieces has its shape.
            assert sorted(map(len, faces)) in shapes


# ------------------------------------------------------------ whole traces

@pytest.mark.parametrize('name', [name for name in MAPS if name != 'random 500'])
def test_s12_repeats_s11_when_the_small_catalogue_is_enough(name):
    faces = MAPS[name]()
    result, reconstruction = solved(faces)

    assert [move.selected for move in result.moves] == [move.selected for move in reduce_to_theta_certified(faces).moves]
    assert result.splits == {} and reconstruction['splits'] == []
    assert reconstruction['certified'] and reconstruction['open_steps'] == []


@pytest.mark.parametrize('name, faces', [('192 faces', lambda: load_map(OPEN_STEP)), ('380 faces', two_sided_map)])
def test_s12_certifies_the_maps_where_s11_takes_an_open_step(name, faces):
    faces, stats = faces(), {}
    assert reduce_to_theta_certified(faces).open_steps == (0,)

    result, reconstruction = solved(faces, stats)
    assert stats['SELECT-S12-RING-12'] == 1 and len(next(filter(None, result.certificates)).vertices) == 12
    assert reconstruction['certified'] and 'SELECT-S12-F5-OPEN' not in stats


@pytest.mark.parametrize('ring', [13, 14, 15, 16])
def test_large_configurations_are_refilled_without_a_table_of_levels(ring, monkeypatch):
    # Try this ring size first in the first two pentagon steps.
    monkeypatch.setattr(unavoidable.UnavoidableReduction, 'catalogue',
                        lambda self: [(ring, large_patterns(ring))][len(self.certificates) // 2:] + [*patterns().items()])
    rng = random.Random(ring)

    class Perturbed(unavoidable.SplitState):
        def restore_step(self, moves, certificate):
            perturb(self, rng, 5)
            super().restore_step(moves, certificate)
    monkeypatch.setattr(unavoidable, 'SplitState', Perturbed)
    stats = {}
    solved(icosahedral_map(3, 2, flips=30, seed=3), stats)

    assert stats[f'SELECT-S12-RING-{ring}'] >= 1


def test_table_free_steps_invert_every_coloring_of_the_smaller_graph():
    checked = Counter()
    for name in ('dodecahedron', 'closed rotation 22', 'inner switch 27'):
        result = unavoidable.reduce_to_theta_unavoidable(MAPS[name]())
        states = list(replay(result.initial, result.moves))
        for i, certificate in enumerate(result.certificates):
            if certificate is not None and states[i + 1].vertex_count <= 48:
                first = i + 1 - certificate.moves
                for colors in colorings(states[i + 1].edges):
                    state = unavoidable.SplitState(states[i + 1].edges, colors)
                    state.restore_step(result.moves[first:i + 1], certificate)
                    assert is_well_colored(states[first].graph(state.colors))
                    checked[len(certificate.vertices)] += 1
    assert checked[6] > 0 and checked[7] > 0


@pytest.mark.parametrize('size', SMALLEST_SIDE)
def test_a_map_is_split_when_no_configuration_matches(size, without, caplog):
    without()
    closings = Counter()
    for seed in range(8):
        for name in SMALL:
            faces, _, whole = joined(name, size, seed)
            stats = {}
            with caplog.at_level(logging.INFO, logger='even_face_wave_unavoidable'):
                result, reconstruction = solved(whole, stats)
            split, (side,) = result.splits[0], reconstruction['splits'][:1]
            kept = result.moves[0].vertices_left
            assert result.moves[0].kind == 'split' and split.closing == CLOSINGS[size][0].name
            assert side['step'] == reconstruction['splits'][-1]['step'] == 1 and len(side['edges']) == size
            assert side['vertices'] == len(split.side) <= result.initial.vertex_count // 2 < kept + 1
            assert stats[f'SELECT-S12-SPLIT-{size}'] == reconstruction['rules'][f'split_{size}'] == 1
            closings[side['other_closing']] += 1
    assert set(closings) <= {closing.name for closing in CLOSINGS[size]} and len(closings) >= min(size, 4) - 2
    assert f'S12 step 1: SELECT-S12-SPLIT-{size}' in caplog.text and 'S12 split at step 1: coloring the other side' in caplog.text


@pytest.mark.parametrize('size', SMALLEST_SIDE)
def test_a_split_is_restored_from_every_coloring_of_the_trace(size, without):
    without()
    for seed in range(4):
        _, _, whole = joined('dodecahedron', size, seed)
        result = unavoidable.reduce_to_theta_unavoidable(whole)
        move = result.moves[0]
        _, after = islice(replay(result.initial, result.moves), 2)
        found = list(colorings(after.edges))
        assert move.kind == 'split' and len(found) > 1
        for colors in found:
            state = unavoidable.SplitState(after.edges, colors)
            assert state.restore_split(move, result.splits[0], 1, {})
            assert is_well_colored(result.initial.graph(state.colors))


def test_splits_can_be_nested(without):
    without()
    most = 0
    for seed in range(6):
        _, reconstruction = solved(glued_map(seed, pieces=6))
        sides = [reconstruction]
        depth = 0
        while any(side['splits'] for side in sides):
            sides = [inner for side in sides for inner in side['splits']]
            depth += 1
        most = max(most, depth)
    assert most >= 2


def test_a_split_replaces_the_open_step_of_s11(without):
    without(small=True)
    stats = {}
    result, reconstruction = solved(two_sided_map(), stats)

    # No configuration of S11 is in the map, but all steps on its two closed sides have a certificate.
    assert result.moves[0].kind == 'split' and stats['SELECT-S12-SPLIT-4'] == 1
    (side,) = reconstruction['splits']
    assert side['vertices'] == 378 and side['certified'] and reconstruction['certified']
    assert 'SELECT-S12-F5-OPEN' not in stats


def test_a_blocked_side_stops_the_reconstruction_at_the_split(without, monkeypatch):
    without()
    _, _, whole = joined('dodecahedron', 4)
    result = unavoidable.reduce_to_theta_unavoidable(whole)
    inner = unavoidable.reconstruct_tait_unavoidable
    monkeypatch.setattr(unavoidable, 'reconstruct_tait_unavoidable', lambda side: {**inner(side), 'status': 'PARTIAL', 'certified': False})
    reconstruction = inner(result)

    assert (reconstruction['status'], reconstruction['next_move']) == ('PARTIAL', 0)
    assert not reconstruction['certified'] and reconstruction['splits'][0]['status'] == 'PARTIAL'
    _, reached = islice(replay(result.initial, result.moves), 2)
    assert is_well_colored(reached.graph(dict(reconstruction['edge_colors'])))


def test_an_open_step_is_reported_when_nothing_else_applies(without, caplog):
    without()
    with caplog.at_level(logging.WARNING, logger='even_face_wave_certified'):
        result, reconstruction = solved(SMALL['dodecahedron']())

    assert result.open_steps == (0,) and not reconstruction['certified']
    assert 'S12 step 1 has no configuration in the catalogue' in caplog.messages[0]


# ------------------------------------------------------------------ exports

def test_the_trace_of_a_split_can_be_replayed(without, tmp_path):
    without()
    _, _, whole = joined('dodecahedron', 5, seed=3)
    result, reconstruction = solved(whole)
    write_trace(result, tmp_path / 'split', reconstruction)

    report = json.loads((tmp_path / 'split.report.json').read_text(encoding='utf-8'))
    move = report['moves'][0]
    assert move['kind'] == 'split' and len(move['edges']) == 5 and len(move['created_edges']) == 10
    assert report['reconstruction_details']['splits'][0]['closing'] == 'pentagon'
    edges = {edge[0]: edge for edge in report['initial_state']['edges']}
    faces = list(report['initial_state']['faces'])
    for move in report['moves']:
        for edge in move['removed_edges']:
            del edges[edge[0]]
        edges.update((edge[0], edge) for edge, _ in move['created_edges'])
        for position, _ in reversed(move['removed_faces']):
            del faces[position]
        for position, face in move['added_faces']:
            faces.insert(position, face)
    assert {tuple(edge) for edge in edges.values()} == set(result.final.edges)
    assert [tuple(face) for face in faces] == list(result.final.g_faces)


def test_s12_cli_exports_the_colored_map_and_the_trace(tmp_path):
    prefix = tmp_path / 's12'
    run = subprocess.run([sys.executable, '4ct.py', '-s12', '-p', 'examples/planar/s11-open-step-192.planar', '-o', str(prefix)],
                         cwd=CT, capture_output=True, text=True, check=True)

    output = run.stdout + run.stderr
    assert 'S12 Tait reconstruction: SUCCESS (189/189 moves restored)' in output
    assert 'Stats: SELECT-S12-RING-12 = 1' in output and 'Stats: SELECT-S12-F5-OPEN = 0' in output
    assert 'Stats: SELECT-S12-SPLIT-5 = 0' in output and 'Stats: SELECT-S11-' not in output
    report = json.loads(Path(f'{prefix}.report.json').read_text(encoding='utf-8'))
    assert report['reconstruction'] == 'SUCCESS' and report['wave_mode'] == 'unavoidable'
    assert report['reconstruction_details']['certified'] and report['reconstruction_details']['splits'] == []
    colored = json.loads(Path(f'{prefix}.colored.planar').read_text(encoding='utf-8'))
    assert [[edge[:2] for edge in face] for face in colored] == [[list(edge) for edge in face] for face in load_map(OPEN_STEP)]
