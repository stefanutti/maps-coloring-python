"""D-reducible configurations and the certified even-face waves, the S11 strategy."""
from collections import Counter
from itertools import islice
import json
import logging
from pathlib import Path
import subprocess
import sys

import networkx as nx
import pytest


CT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CT), str(CT / 'experiments'), str(CT / 'tests')]

import even_face_wave_certified as certified
from ct_graph_utils import is_well_colored
from even_face_wave import validate
from even_face_wave_local import replay
from even_face_wave_reducible import TaitState, diamond_levels, reduce_to_theta_reducible_first, restore_colors
from certified_waves_study import icosahedral_map
from reducible_configurations import CATALOGUE, parse_configuration, patterns, reducibility_levels
from reducible_first_study import load_map
from test_selection10 import MAPS, colorings, embedding


def reflected(faces):
    return [[(v, u) for u, v in reversed(face)] for face in faces]


CASES = {**MAPS,
         'random 500': lambda: load_map('r1:500:24'),
         'isolated pentagons': lambda: icosahedral_map(3, 0),
         'inner switch 27 reflected': lambda: reflected(MAPS['inner switch 27']())}


@pytest.mark.parametrize('ring', CATALOGUE)
def test_the_catalogue_lists_discs_with_an_even_step(ring):
    readable = {pattern.configuration for found in patterns()[ring].values() for pattern in found}
    for configuration in CATALOGUE[ring]:
        faces = parse_configuration(configuration)
        assert min(map(len, faces)) >= 5 and configuration in readable
        # Neighboring faces agree at every vertex and a single boundary meets all outgoing edges.
        assert all(faces[other][(faces[other].index(i) + 1) % len(faces[other])] == face[j - 1]
                   for i, face in enumerate(faces) for j, other in enumerate(face) if other is not None)
        assert sum(face[j] is None and face[j - 1] is None for face in faces for j in range(len(face))) == ring


# The catalogue command of the study checks every configuration in parallel.
@pytest.mark.parametrize('ring, sample', [(6, 1), (7, 1), (8, 1), (9, 1), (10, 7), (11, 30)])
def test_configurations_of_the_catalogue_are_d_reducible(ring, sample):
    for configuration in CATALOGUE[ring][::sample]:
        # All words with the same parity for the three colors have a level.
        assert len(reducibility_levels(configuration)) == (3 ** ring + 3 * (-1) ** ring) // 4


def test_levels_agree_with_the_birkhoff_diamond_of_s10():
    (diamond,) = CATALOGUE[6]

    assert Counter(reducibility_levels(diamond).values()) == Counter(diamond_levels().values())


@pytest.mark.parametrize('configuration', ['-----', 'b---- a----', 'b---c ac--- a---b', 'b---c acd-- a--db bc----'])
def test_irreducible_configurations_are_rejected(configuration):
    with pytest.raises(ValueError, match='not D-reducible'):
        reducibility_levels(configuration)


@pytest.mark.parametrize('name', CASES)
def test_s11_reaches_theta_and_restores_the_map_with_a_complete_certificate(name):
    result = certified.reduce_to_theta_certified(CASES[name]())

    assert result.final.is_theta and result.open_steps == ()
    assert len(result.certificates) == len(result.moves)
    states = list(replay(result.initial, result.moves))
    assert states[-1] == result.final
    for i, (move, certificate) in enumerate(zip(result.moves, result.certificates)):
        validate(states[i + 1])
        if certificate is not None:
            before = states[i + 1 - certificate.moves]
            # The deleted edges lie inside the configuration, and its boundary has one outgoing edge per vertex.
            assert set(result.moves[i + 1 - certificate.moves].selected) < certificate.edges
            outgoing = [edge for edge, u, v in before.edges for end in (u, v)
                        if edge not in certificate.edges and end in certificate.vertices]
            assert len(outgoing) == len(certificate.vertices) == len(set(certificate.vertices))
            merged = [len(face) for face in states[i].g_faces if {abs(dart) for dart in face} & set(move.selected)]
            assert move.kind == 'start' and sum(merged) % 2 == 0
        elif len(move.boundary) == 5:
            assert result.certificates[i + 1].moves == 2
    reconstruction = certified.reconstruct_tait_certified(result)
    assert reconstruction['status'] == 'SUCCESS' and reconstruction['restored_moves'] == len(result.moves)
    assert reconstruction['certified'] and not any('pentagon' in rule for rule in reconstruction['rules'])
    assert is_well_colored(result.initial.graph(dict(reconstruction['edge_colors'])))


def test_certified_steps_invert_every_coloring_of_the_smaller_graph():
    checked = Counter()
    for name in ('dodecahedron', 'two-edge cut', 'closed rotation 22', 'closed rotation 26', 'inner switch 27'):
        result = certified.reduce_to_theta_certified(CASES[name]())
        states = list(replay(result.initial, result.moves))
        for i, certificate in enumerate(result.certificates):
            if certificate is not None and states[i + 1].vertex_count <= 48:
                first = i + 1 - certificate.moves
                for colors in colorings(states[i + 1].edges):
                    state = certified.ConfigurationState(states[i + 1].edges, colors)
                    state.restore_step(result.moves[first:i + 1], certificate)
                    assert is_well_colored(states[first].graph(state.colors))
                    checked[len(certificate.vertices)] += 1
                    checked['most rounds'] = max(checked['most rounds'], state.rules['longest_configuration'])
    assert checked[6] > 0 and checked[7] > 0 and checked['most rounds'] >= 2


def test_a_step_with_two_mergers_is_restored_as_a_whole():
    result = certified.reduce_to_theta_certified(CASES['random 500']())

    double = [i for i, certificate in enumerate(result.certificates) if certificate is not None and certificate.moves == 2]
    assert double
    for i in double:
        first, second = result.moves[i - 1:i + 1]
        assert (first.kind, second.kind) == ('single', 'start') and result.certificates[i - 1] is None
        assert len(first.boundary) == len(second.boundary) == 5


def test_s11_avoids_the_inner_switch_and_falls_back_on_s10_without_a_catalogue(monkeypatch, caplog):
    faces = MAPS['inner switch 27']()
    assert 'pentagon_inner_switch' not in certified.reconstruct_tait_certified(certified.reduce_to_theta_certified(faces))['rules']

    monkeypatch.setattr(certified, 'patterns', dict)
    stats = {}
    with caplog.at_level(logging.WARNING, logger='even_face_wave_certified'):
        result = certified.reduce_to_theta_certified(faces, stats)
    assert [move.selected for move in result.moves] == [move.selected for move in reduce_to_theta_reducible_first(faces).moves]
    assert result.open_steps[0] == 0 and stats['SELECT-S11-F5-OPEN'] == len(result.open_steps) == len(caplog.messages)
    assert 'S11 step 1 has no configuration in the catalogue' in caplog.messages[0]
    reconstruction = certified.reconstruct_tait_certified(result)
    assert reconstruction['status'] == 'SUCCESS' and not reconstruction['certified'] and reconstruction['open_steps'][0] == 1

    # The first merger is the last one to be restored.
    restore = certified.ConfigurationState.restore_open_step
    monkeypatch.setattr(certified.ConfigurationState, 'restore_open_step',
                        lambda self, move: move is not result.moves[0] and restore(self, move))
    reconstruction = certified.reconstruct_tait_certified(result)
    assert (reconstruction['status'], reconstruction['next_move']) == ('PARTIAL', 0)
    assert reconstruction['restored_moves'] == len(result.moves) - 1
    _, reached = islice(replay(result.initial, result.moves), 2)
    assert is_well_colored(reached.graph(dict(reconstruction['edge_colors'])))


def test_open_steps_follow_the_rules_of_s10(monkeypatch):
    monkeypatch.setattr(certified, 'patterns', dict)
    rules = Counter()
    for name in ('dodecahedron', 'closed rotation 22', 'closed rotation 26', 'inner switch 27', 'random 150'):
        whole = reduce_to_theta_reducible_first(CASES[name]())
        result = certified.reduce_to_theta_certified(CASES[name]())
        expected = TaitState(whole.final.edges, certified.theta_colors(whole.final))
        for move, same in zip(reversed(result.moves), reversed(whole.moves)):
            state = certified.ConfigurationState(same.after.edges, expected.colors)
            known = Counter(expected.rules)
            assert restore_colors(same, expected)
            if len(move.boundary) == 5:
                assert state.restore_open_step(move) and is_well_colored(same.before.graph(state.colors))
                if expected.rules['pentagon_diamond'] == known['pentagon_diamond']:
                    assert state.colors == expected.colors
                rules.update(rule for rule in state.rules if not rule.startswith('longest'))
    assert min(rules[rule] for rule in ('pentagon_direct', 'pentagon_rotation', 'pentagon_inner_switch')) > 0


def test_isolated_pentagons_need_a_larger_configuration():
    faces = icosahedral_map(3, 0)
    assert Counter(map(len, faces)) == {5: 12, 6: 80}

    stats = {}
    result = certified.reduce_to_theta_certified(faces, stats)
    assert len(result.certificates[1].vertices) == 11 and stats['SELECT-S11-RING-11'] == 1


def test_mirror_images_of_a_configuration_are_recognized():
    faces = icosahedral_map(2, 1, flips=6, seed=6)

    for presented in (faces, reflected(faces)):
        certificates = certified.reduce_to_theta_certified(presented).certificates
        assert len(next(filter(None, certificates)).vertices) == 8


def test_a_map_without_any_configuration_of_the_catalogue_is_reported():
    faces = load_map(str(CT / 'examples' / 'planar' / 's11-open-step-192.planar'))
    assert Counter(map(len, faces)) == {5: 72, 6: 60, 7: 60}

    for presented in (faces, reflected(faces)):
        result = certified.reduce_to_theta_certified(presented)
        reconstruction = certified.reconstruct_tait_certified(result)
        assert result.open_steps == (0,)
        assert reconstruction['status'] == 'SUCCESS' and not reconstruction['certified']


def test_s11_counts_and_logs_every_step(caplog):
    stats = {}
    with caplog.at_level(logging.INFO, logger='even_face_wave_certified'):
        result = certified.reduce_to_theta_certified(MAPS['inner switch 27'](), stats)

    steps = [message for message in caplog.messages if message.startswith('S11 step ')]
    assert len(steps) == len(result.moves) == sum(count for name, count in stats.items() if name.startswith('SELECT-S11-'))
    assert steps[0] == ('S11 step 1: SELECT-S11-RING-7 edge (29, 30) '
                        '(case: 5, 5 -> 6, configuration: 5-5-5-6, faces left: 26)')
    assert caplog.messages[-1].startswith('S11 certificate: every step has a proven inverse')


def test_dodecahedron_uses_only_the_smallest_ring():
    stats = {}
    certified.reduce_to_theta_certified(embedding(nx.dodecahedral_graph()), stats)

    assert stats['SELECT-S11-RING-6'] == 1 and stats['S11-MAX-FACE'] == 6


def test_the_study_enumerates_the_same_small_configurations():
    run = subprocess.run([sys.executable, 'experiments/certified_waves_study.py', '--jobs', '2', 'catalogue', '--ring', '8'],
                         cwd=CT, capture_output=True, text=True, check=True)

    assert "by ring {6: 1, 7: 1, 8: 5}" in run.stdout
    assert 'enumeration exhausted' in run.stdout and 'same as the catalogue: True' in run.stdout


def test_s11_cli_exports_the_colored_map_and_the_trace(tmp_path):
    prefix = tmp_path / 's11'
    run = subprocess.run([sys.executable, '4ct.py', '-s11', '-p', 'examples/planar/s10-inner-switch-27.planar', '-o', str(prefix)],
                         cwd=CT, capture_output=True, text=True, check=True)

    output = run.stdout + run.stderr
    assert 'S11 Tait reconstruction: SUCCESS (24/24 moves restored)' in output
    assert 'Stats: SELECT-S11-RING-7 = 1' in output and 'Stats: S11-REBUILD-CONFIGURATION = 2' in output
    assert 'Stats: SELECT-S10-' not in output
    report = json.loads(Path(f'{prefix}.report.json').read_text(encoding='utf-8'))
    assert report['reconstruction'] == 'SUCCESS' and report['wave_mode'] == 'certified'
    assert report['reconstruction_details']['certified'] and report['reconstruction_details']['open_steps'] == []
    colored = json.loads(Path(f'{prefix}.colored.planar').read_text(encoding='utf-8'))
    assert [[edge[:2] for edge in face] for face in colored] == [[list(edge) for edge in face] for face in MAPS['inner switch 27']()]
