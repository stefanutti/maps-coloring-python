"""Even-face waves inside D-reducible configurations with their Tait inverse, the S11 strategy.

S11 follows S10 on faces below five. When every face has at least five sides, it
deletes a pentagon side inside a configuration of the catalogue. Such a step is
inverted for every Tait coloring of the smaller graph, with no rotation and no
inner switch. Without a match S11 falls back on the open pentagon step of S10
and reports it, because its inverse is not guaranteed.
See docs/proof/certified_even_waves-v1.md.
"""

from dataclasses import dataclass, replace
import logging
from typing import Tuple

from ct_graph_utils import VALID_COLORS, is_well_colored
from even_face_wave import Candidate, Result, WaveState, _FaceAdjacency, _darts, _try_move
from even_face_wave_reducible import (CLOSED_ROTATION, TaitState, _around, _keeps_wave_even, _select_pentagon_step,
                                      _select_small_face, restore_colors)
from reducible_configurations import patterns, reducibility_levels


logger = logging.getLogger(__name__)
MODE = 'certified'


@dataclass(frozen=True)
class Certificate:
    """The configuration around one step, in the state before its first merger."""
    configuration: str
    moves: int
    edges: frozenset
    vertices: Tuple[int, ...]


@dataclass(frozen=True)
class CertifiedResult(Result):
    """A trace with the certificate of each step at the index of its last merger."""
    certificates: tuple = ()
    # Indices of the first mergers of the steps without a guarantee.
    open_steps: tuple = ()


def _select_certified_step(faces, adjacency, rank):
    """Find an even pentagon step in a configuration with the smallest ring.

    Ties follow S10: the smaller sum of the side faces, the longer neighbor and
    then the input order of the vertices. Return the ring size, the pattern and
    the matched faces, or None.
    """
    for ring, by_length in patterns().items():
        best = None
        for index, face in enumerate(faces):
            if len(face) == 5:
                for position, (dart, neighbor, a, b) in enumerate(_around(faces, adjacency, index)):
                    candidates = by_length.get(len(faces[neighbor]), ())
                    if candidates:
                        key = len(faces[a]) + len(faces[b]), -len(faces[neighbor]), rank(dart)
                        if best is None or key < best[0]:
                            for pattern in candidates:
                                placed = pattern.place(faces, adjacency.face_of, index, position)
                                if placed is not None:
                                    best = key, pattern, placed
                                    break
        if best is not None:
            return ring, *best[1:]
    return None


class _Reduction:
    """The state, the trace and the counters of one S11 reduction."""

    def __init__(self, g_faces, stats):
        self.initial = self.state = WaveState.from_faces(g_faces)
        self.stats = stats
        self.moves = []
        self.certificates = {}
        self.open_steps = []
        self.order = {}
        for face in g_faces:
            for u, _ in face:
                self.order.setdefault(u, len(self.order))
        self._refresh()

    def _refresh(self):
        self.darts = _darts(self.state.edges)
        self.adjacency = _FaceAdjacency(self.state.g_faces)

    def rank(self, dart):
        # Vertices keep their names through every merger.
        u, v = self.darts[dart]
        return self.order[u], self.order[v]

    def close_wave(self):
        # The active face lost its parity or gives way to a new wave.
        if self.state.wave is not None:
            self.state = replace(self.state, wave=None)
            self.moves[-1] = replace(self.moves[-1], after=self.state)

    def apply(self, stat, kind, dart, index, note=''):
        first, second = (len(self.state.g_faces[i]) for i in (index, self.adjacency.face_of[-dart]))
        merged = first + second - 4
        ends = self.darts[dart]
        self.moves.append(_try_move(self.state, Candidate(kind, (dart,), index), MODE, adjacency=self.adjacency))
        self.state = self.moves[-1].after
        self._refresh()
        self.stats[stat] = self.stats.get(stat, 0) + 1
        self.stats['S11-MAX-FACE'] = max(self.stats.get('S11-MAX-FACE', 0), merged)
        logger.info('S11 step %s: %s edge %s (case: %s, %s -> %s, %sfaces left: %s)',
                    len(self.moves), stat, ends, first, second, merged, note, len(self.state.g_faces))

    def small_face_step(self, index, dart):
        if not _keeps_wave_even(self.state, self.adjacency, index, dart):
            self.close_wave()
        length = len(self.state.g_faces[index])
        self.apply(f'SELECT-S11-F{length}', 'digon' if length == 2 else 'single', dart, index)

    def pentagon_step(self):
        """Start a wave with one merger, or with two when the neighbor is even."""
        faces = self.state.g_faces
        self.close_wave()
        match = _select_certified_step(faces, self.adjacency, self.rank)
        if match is None:
            _, index, dart, hexagon = _select_pentagon_step(faces, self.adjacency, self.rank)
            stat, note = 'SELECT-S11-F5-OPEN', ''
            self.open_steps.append(len(self.moves))
            logger.warning('S11 step %s has no configuration in the catalogue: its inverse is not guaranteed', len(self.moves) + 1)
        else:
            ring, pattern, placed = match
            index, position = placed[0]
            dart = faces[index][position]
            hexagon = placed[pattern.hexagon][0] if pattern.hexagon else None
            stat = f'SELECT-S11-RING-{ring}'
            note = f"configuration: {'-'.join(map(str, sorted(pattern.lengths)))}, "
            certificate = Certificate(pattern.configuration, 1 if hexagon is None else 2,
                                      frozenset(abs(d) for i, _ in placed for d in faces[i]),
                                      tuple(pattern.outgoing_vertices(faces, placed, self.darts)))
        if hexagon is None:
            self.apply(stat, 'start', dart, index, note)
        else:
            # The hexagon loses the common vertex. It is then a pentagon and
            # meets the merged face along a single replacement edge.
            (between,) = {abs(d) for d in faces[index]} & {abs(d) for d in faces[hexagon]}
            self.apply(stat, 'single', dart, index, note)
            edge = next(edge_id for (edge_id, _, _), path in self.moves[-1].created if between in map(abs, path))
            dart = min((edge, -edge), key=lambda d: len(self.state.g_faces[self.adjacency.face_of[d]]))
            self.apply('SELECT-S11-F5-HEXAGON', 'start', dart, self.adjacency.face_of[dart])
        if match is not None:
            self.certificates[len(self.moves) - 1] = certificate


def reduce_to_theta_certified(g_faces, stats=None):
    """Reduce to Theta, preferring pentagon steps with a proven inverse.

    The optional dictionary receives the SELECT-S11-* and S11-MAX-FACE counters.
    """
    reduction = _Reduction(g_faces, {} if stats is None else stats)
    while not reduction.state.is_theta:
        small = _select_small_face(reduction.state.g_faces, reduction.adjacency, reduction.rank)
        if small is None:
            reduction.pentagon_step()
        else:
            reduction.small_face_step(*small)
    moves = tuple(reduction.moves)
    if reduction.open_steps:
        logger.info('S11 certificate: %s of the pentagon steps have no guarantee', len(reduction.open_steps))
    else:
        logger.info('S11 certificate: every step has a proven inverse, so the reconstruction cannot stop')
    return CertifiedResult('SUCCESS', 'theta', MODE, reduction.initial, reduction.state, moves, (),
                           certificates=tuple(reduction.certificates.get(i) for i in range(len(moves))),
                           open_steps=tuple(reduction.open_steps))


class ConfigurationState(TaitState):
    """A Tait coloring that can also refill a D-reducible configuration."""

    def restore_step(self, moves, certificate):
        """Undo the mergers of a certified step together.

        Empty the whole configuration, make switches outside it that lower its
        level and color it again.
        """
        for move in reversed(moves):
            self.expand(move.removed_edges, move.created)
            # Any color will do on the way: the configuration is emptied next.
            self.colors[move.selected[0]] = VALID_COLORS[0]
        for edge in certificate.edges:
            self.colors.pop(edge, None)
        levels = reducibility_levels(certificate.configuration)
        terminals = self._terminals(certificate.vertices, certificate.edges)
        word = sum((VALID_COLORS.index(self.colors[edge]) + 1) << 2 * i for i, edge in enumerate(terminals))
        rounds = 0
        while levels[word]:
            options = [option for fixed in VALID_COLORS for option in self._switches(certificate.vertices, terminals, fixed)]
            mask, pair, paths = min(options, key=lambda option: levels[word ^ option[0]])
            if levels[word ^ mask] >= levels[word]:
                raise ValueError('S11 found no switch to a lower level')
            for path in paths:
                self._flip(path, pair)
            word ^= mask
            rounds += 1
        if not self.fill(certificate.edges):
            raise ValueError('S11 could not recolor a configuration')
        self.rules['configuration'] += 1
        self.rules['longest_configuration'] = max(self.rules['longest_configuration'], rounds)

    def _switches(self, vertices, terminals, fixed):
        """List the switches of some, but not all, chains in the colors other than the fixed one."""
        pair = tuple(color for color in VALID_COLORS if color != fixed)
        digit = VALID_COLORS.index(fixed) + 1
        pending = [i for i, edge in enumerate(terminals) if self.colors[edge] != fixed]
        chains = []
        while pending:
            i = pending.pop(0)
            end, path = self._walk(vertices[i], terminals[i], pair, vertices)
            j = vertices.index(end)
            pending.remove(j)
            chains.append((digit << 2 * i | digit << 2 * j, path))
        switches = [(0, pair, [])]
        for mask, path in chains[1:]:
            switches += [(other ^ mask, pair, paths + [path]) for other, _, paths in switches]
        return switches[1:]


def reconstruct_tait_certified(result):
    """Color Theta and invert an S11 trace, with the S10 rules on its other steps."""
    final = result.final
    state = ConfigurationState(final.edges, {edge: color for (edge, _, _), color in zip(final.edges, VALID_COLORS)})
    left = len(result.moves)
    blocked = False
    while left and not blocked:
        certificate = result.certificates[left - 1]
        if certificate is not None:
            state.restore_step(result.moves[left - certificate.moves:left], certificate)
            left -= certificate.moves
        elif restore_colors(result.moves[left - 1], state):
            left -= 1
        else:
            blocked = True
    reached = result.moves[left - 1].after if blocked else result.initial
    if not is_well_colored(reached.graph(state.colors)):
        raise ValueError('S11 produced an invalid Tait coloring during reconstruction')
    restored = result.moves[left:]
    return {'status': 'PARTIAL' if blocked and restored else 'NOT_VERIFIED' if blocked else 'SUCCESS',
            'restored_moves': len(restored), 'restored_digons': sum(move.kind == 'digon' for move in restored),
            'next_move': left - 1 if blocked else None, 'blocked_reason': CLOSED_ROTATION if blocked else None,
            'rules': dict(sorted(state.rules.items())),
            'certified': not result.open_steps, 'open_steps': [i + 1 for i in result.open_steps],
            'edge_colors': [(edge, state.colors[edge]) for edge, _, _ in reached.edges]}
