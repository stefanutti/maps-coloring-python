"""The map changed in place by S11 and S12, compared with the whole states of S9 and S10."""
from collections import Counter
from dataclasses import replace
from pathlib import Path
import random
import sys

import pytest


CT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CT), str(CT / 'experiments'), str(CT / 'tests')]

import even_face_wave_certified as certified
from certified_waves_study import icosahedral_map, perturb, read_map
from ct_graph_utils import VALID_COLORS, is_well_colored
from even_face_wave import Candidate, InvalidMove, WaveState, _FaceAdjacency, _try_move, validate
from even_face_wave_local import LocalMap, replay
from even_face_wave_reducible import _around, _select_pentagon_step
from reducible_configurations import patterns
from test_selection10 import MAPS, colorings


CASES = {**MAPS,
         'random 200': lambda: read_map('r1:200:3'),
         'long faces': lambda: read_map('r2:200:1'),
         'isolated pentagons': lambda: icosahedral_map(3, 0),
         'flipped': lambda: icosahedral_map(3, 2, flips=30, seed=4),
         'open step 192': lambda: read_map(str(CT / 'examples' / 'planar' / 's11-open-step-192.planar'))}


class CheckedMap(LocalMap):
    """A map that repeats every merger on a whole state."""
    kinds = Counter()

    def merge(self, kind, dart):
        position = self.position(self.adjacency.face_of[dart])
        expected = _try_move(self.state(), Candidate(kind, (dart,), position), certified.MODE)
        move = super().merge(kind, dart)
        for name in ('kind', 'face', 'selected', 'vertices', 'removed_edges', 'created', 'restart', 'event',
                     'vertices_left', 'next_edge_id', 'wave_after', 'wave_length'):
            assert getattr(move, name) == getattr(expected, name), name
        assert list(map(list, move.face_changes)) == list(map(list, expected.face_changes))
        assert len(move.face_changes[0]) <= 4 and len(move.face_changes[1]) <= 3
        assert move.boundary == expected.before.g_faces[position]
        assert self.state() == expected.after
        fresh = _FaceAdjacency(expected.after.g_faces)
        assert {d: self.position(index) for d, index in self.adjacency.face_of.items()} == fresh.face_of
        assert {tuple(sorted(map(self.position, pair))): count for pair, count in self.adjacency.shared.items()} == fresh.shared
        self.kinds[kind, move.restart] += 1
        return move


def complete_search(state, rank, catalogue):
    """Look for the best certified step among all the pentagons of a state."""
    faces, adjacency = state.g_faces, _FaceAdjacency(state.g_faces)
    for ring, by_length in catalogue:
        found = []
        for index, face in enumerate(faces):
            if len(face) == 5:
                for position, (dart, neighbor, a, b) in enumerate(_around(faces, adjacency, index)):
                    for pattern in by_length.get(len(faces[neighbor]), ()):
                        placed = pattern.place(faces, adjacency.face_of, index, position)
                        if placed is not None:
                            key = len(faces[a]) + len(faces[b]), -len(faces[neighbor]), rank(dart), index
                            found.append((key, ring, pattern, placed))
                            break
        if found:
            return min(found, key=lambda match: match[0])[1:]
    return None


class CheckedReduction(certified.CertifiedReduction):
    """A reduction that repeats every choice on the whole state."""
    found = Counter()

    def best_match(self):
        match, current = super().best_match(), self.current
        state = current.state()
        expected = complete_search(state, current.rank, self.catalogue())
        diamond, *_ = _select_pentagon_step(state.g_faces, _FaceAdjacency(state.g_faces), current.rank)
        if expected is None:
            assert match is None
        else:
            ring, pattern, placed = match
            assert (ring, pattern) == expected[:2]
            assert [(current.position(index), position) for index, position in placed] == expected[2]
        # The rules of S11 for an open step rely on this.
        assert not diamond or match[0] == 6
        self.found[match and match[0]] += 1
        return match

    def small_face_step(self, index):
        faces, position = self.current.state().g_faces, self.current.position(index)
        rank = self.current.rank
        assert position == min((len(face), min(map(rank, face)), i) for i, face in enumerate(faces))[-1]
        super().small_face_step(index)


def test_every_step_agrees_with_the_whole_states(monkeypatch):
    monkeypatch.setattr(certified, 'LocalMap', CheckedMap)
    monkeypatch.setattr(certified, 'CertifiedReduction', CheckedReduction)
    for name in CASES:
        result = certified.reduce_to_theta_certified(CASES[name]())
        states = list(replay(result.initial, result.moves))
        assert states[-1] == result.final and len(states) == len(result.moves) + 1
        for state in states:
            validate(state)

    assert set(CheckedMap.kinds) == {('digon', False), ('single', False), ('start', False)}
    assert set(CheckedReduction.found) >= {None, 6, 7, 8, 11}


def test_random_mergers_agree_with_the_whole_states():
    rng, reasons = random.Random(5), Counter()
    CheckedMap.kinds.clear()
    for name in ('cube', 'dodecahedron', 'two-edge cut', 'digons', 'waterworld-8', 'random 60'):
        for _ in range(12):
            state = WaveState.from_faces(MAPS[name]())
            order = {vertex: vertex for _, *ends in state.edges for vertex in ends}
            while not state.is_theta:
                face = rng.choice(state.g_faces)
                kind, dart = 'digon' if len(face) == 2 else rng.choice(('single', 'start')), rng.choice(face)
                even = [i for i, other in enumerate(state.g_faces) if len(other) % 2 == 0]
                state = replace(state, wave=rng.choice([None, *even]))
                try:
                    current = CheckedMap(state, order)
                    current.merge(kind, dart)
                    state = current.state()
                except InvalidMove as error:
                    # The two versions reject the same mergers. The map in place is then lost.
                    with pytest.raises(InvalidMove, match=str(error)):
                        LocalMap(state, order).merge(kind, dart)
                    reasons[str(error)] += 1

    assert set(CheckedMap.kinds) == {('digon', False), ('digon', True), ('single', False), ('start', False)}
    assert set(reasons) == {'cut_creates_bridge', 'invalid_wave'}


def test_small_faces_are_restored_from_every_coloring():
    rules = Counter()
    for name in ('cube', 'dodecahedron', 'two-edge cut', 'digons', 'closed rotation 22', 'inner switch 27'):
        result = certified.reduce_to_theta_certified(MAPS[name]())
        states = list(replay(result.initial, result.moves))
        for move, before, after in zip(result.moves, states, states[1:]):
            if len(move.boundary) < 5 and after.vertex_count <= 28:
                for colors in colorings(after.edges):
                    state = certified.ConfigurationState(after.edges, colors)
                    state.restore_small_face(move)
                    assert is_well_colored(before.graph(state.colors)) and state.colors.keys() == state.ends.keys()
                    rules.update(state.rules)
    assert min(rules[rule] for rule in ('digon_direct', 'triangle_direct', 'quadrilateral_direct', 'quadrilateral_one_switch')) > 0


def test_only_the_longest_chain_is_left_out():
    rng, seen = random.Random(1), Counter()
    result = certified.reduce_to_theta_certified(icosahedral_map(3, 2, flips=30, seed=4))
    colors = dict(certified.reconstruct_tait_certified(result)['edge_colors'])
    # Empty a configuration that is still whole in the initial map and compare its chains with complete walks.
    for certificate in filter(None, result.certificates):
        if certificate.edges <= colors.keys():
            state, vertices = certified.ConfigurationState(result.initial.edges, colors), certificate.vertices
            perturb(state, rng, 5)
            for edge in certificate.edges:
                del state.colors[edge]
            terminals = state._terminals(vertices, certificate.edges)
            for fixed in VALID_COLORS:
                pair = tuple(color for color in VALID_COLORS if color != fixed)
                chains = {}
                for vertex, edge in zip(vertices, terminals):
                    if state.colors[edge] != fixed:
                        end, path = state._walk(vertex, edge, pair, vertices)
                        chains[frozenset((vertex, end))] = sorted(path)
                shorter = {frozenset((vertices[i], vertices[j])): sorted(path)
                           for i, j, path in state._shorter_chains(vertices, terminals, fixed)}
                assert shorter.items() <= chains.items() and len(chains) - len(shorter) == bool(chains)
                # Chains whose lengths differ by one can finish in any order.
                left = [len(path) for ends, path in chains.items() if ends not in shorter]
                assert not left or left[0] + 1 >= max(map(len, chains.values()))
                seen[len(chains)] += 1
    assert seen[2] and seen[3]
