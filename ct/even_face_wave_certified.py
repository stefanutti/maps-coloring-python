"""Even-face waves inside D-reducible configurations with their Tait inverse, the S11 strategy.

S11 follows S10 on faces below five. When every face has at least five sides, it
deletes a pentagon side inside a configuration of the catalogue. Such a step is
inverted for every Tait coloring of the smaller graph, with no rotation and no
inner switch. Without a match S11 falls back on the open pentagon step of S10
and reports it, because its inverse is not guaranteed. S12 derives from the
classes of this module.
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


def _select_certified_step(faces, adjacency, rank, catalogue):
    """Find an even pentagon step in a configuration with the smallest ring.

    Ties follow S10: the smaller sum of the side faces, the longer neighbor and
    then the input order of the vertices. The catalogue lists the patterns of each
    ring size in increasing order. Return the ring size, the pattern and the
    matched faces, or None.
    """
    for ring, by_length in catalogue:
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


class CertifiedReduction:
    """The state, the trace and the counters of one S11 reduction."""
    label = 'S11'

    def __init__(self, initial, stats):
        self.initial = self.state = initial
        self.stats = stats
        self.moves = []
        self.certificates = {}
        self.open_steps = []
        self._refresh()
        self.order = {}
        for face in initial.g_faces:
            for dart in face:
                self.order.setdefault(self.darts[dart][0], len(self.order))

    def catalogue(self):
        return patterns().items()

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
        longest = f'{self.label}-MAX-FACE'
        self.stats[longest] = max(self.stats.get(longest, 0), merged)
        logger.info('%s step %s: %s edge %s (case: %s, %s -> %s, %sfaces left: %s)',
                    self.label, len(self.moves), stat, ends, first, second, merged, note, len(self.state.g_faces))

    def small_face_step(self, index, dart):
        if not _keeps_wave_even(self.state, self.adjacency, index, dart):
            self.close_wave()
        length = len(self.state.g_faces[index])
        self.apply(f'SELECT-{self.label}-F{length}', 'digon' if length == 2 else 'single', dart, index)

    def pentagon_step(self):
        """Start a wave inside a configuration, when there is one."""
        self.close_wave()
        match = _select_certified_step(self.state.g_faces, self.adjacency, self.rank, self.catalogue())
        if match is None:
            self.uncovered_step()
        else:
            ring, pattern, placed = match
            faces = self.state.g_faces
            index, position = placed[0]
            certificate = Certificate(pattern.configuration, 2 if pattern.hexagon else 1,
                                      frozenset(abs(d) for i, _ in placed for d in faces[i]),
                                      tuple(pattern.outgoing_vertices(faces, placed, self.darts)))
            self.even_step(f'SELECT-{self.label}-RING-{ring}', index, faces[index][position],
                           placed[pattern.hexagon][0] if pattern.hexagon else None,
                           f"configuration: {'-'.join(map(str, sorted(pattern.lengths)))}, ")
            self.certificates[len(self.moves) - 1] = certificate

    def uncovered_step(self):
        """Take the open step of S10 on a map without any configuration."""
        _, index, dart, hexagon = _select_pentagon_step(self.state.g_faces, self.adjacency, self.rank)
        self.open_steps.append(len(self.moves))
        logger.warning('%s step %s has no configuration in the catalogue: its inverse is not guaranteed',
                       self.label, len(self.moves) + 1)
        self.even_step(f'SELECT-{self.label}-F5-OPEN', index, dart, hexagon)

    def even_step(self, stat, index, dart, hexagon, note=''):
        """Merge a pentagon with one neighbor, or with two when the first is even."""
        if hexagon is None:
            self.apply(stat, 'start', dart, index, note)
        else:
            # The hexagon loses the common vertex. It is then a pentagon and
            # meets the merged face along a single replacement edge.
            faces = self.state.g_faces
            (between,) = {abs(d) for d in faces[index]} & {abs(d) for d in faces[hexagon]}
            self.apply(stat, 'single', dart, index, note)
            edge = next(edge_id for (edge_id, _, _), path in self.moves[-1].created if between in map(abs, path))
            dart = min((edge, -edge), key=lambda d: len(self.state.g_faces[self.adjacency.face_of[d]]))
            self.apply(f'SELECT-{self.label}-F5-HEXAGON', 'start', dart, self.adjacency.face_of[dart])

    def run(self):
        while not self.state.is_theta:
            small = _select_small_face(self.state.g_faces, self.adjacency, self.rank)
            if small is None:
                self.pentagon_step()
            else:
                self.small_face_step(*small)
        if self.open_steps:
            logger.info('%s certificate: %s of the pentagon steps have no guarantee', self.label, len(self.open_steps))
        else:
            logger.info('%s certificate: every step has a proven inverse, so the reconstruction cannot stop', self.label)


def reduce_to_theta_certified(g_faces, stats=None):
    """Reduce to Theta, preferring pentagon steps with a proven inverse.

    The optional dictionary receives the SELECT-S11-* and S11-MAX-FACE counters.
    """
    reduction = CertifiedReduction(WaveState.from_faces(g_faces), {} if stats is None else stats)
    reduction.run()
    moves = tuple(reduction.moves)
    return CertifiedResult('SUCCESS', 'theta', MODE, reduction.initial, reduction.state, moves, (),
                           certificates=tuple(reduction.certificates.get(i) for i in range(len(moves))),
                           open_steps=tuple(reduction.open_steps))


class ConfigurationState(TaitState):
    """A Tait coloring that can also refill a D-reducible configuration."""

    def restore_last(self, result, left):
        """Undo the last merger of a trace, or its last certified step.

        Return the number of mergers undone, 0 when the merger is blocked.
        """
        certificate = result.certificates[left - 1]
        if certificate is None:
            return int(restore_colors(result.moves[left - 1], self))
        self.restore_step(result.moves[left - certificate.moves:left], certificate)
        return certificate.moves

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
        rounds = self.reach_extension(certificate, self._terminals(certificate.vertices, certificate.edges))
        if not self.fill(certificate.edges):
            raise ValueError('A D-reducible configuration could not be recolored')
        self.rules['configuration'] += 1
        self.rules['longest_configuration'] = max(self.rules['longest_configuration'], rounds)

    def reach_extension(self, certificate, terminals):
        """Follow the table of levels until the outgoing colors extend. Return the number of rounds."""
        levels = reducibility_levels(certificate.configuration)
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
        return rounds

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
    return rebuild(result, ConfigurationState(result.final.edges, theta_colors(result.final)))


def theta_colors(theta):
    return {edge: color for (edge, _, _), color in zip(theta.edges, VALID_COLORS)}


def rebuild(result, state):
    """Invert a trace from a coloring of its final state, as far as the rules allow."""
    left, undone = len(result.moves), 1
    while left and undone:
        undone = state.restore_last(result, left)
        left -= undone
    blocked = left > 0
    reached = result.moves[left - 1].after if blocked else result.initial
    if not is_well_colored(reached.graph(state.colors)):
        raise ValueError('The reconstruction produced an invalid Tait coloring')
    restored = result.moves[left:]
    return {'status': 'PARTIAL' if blocked and restored else 'NOT_VERIFIED' if blocked else 'SUCCESS',
            'restored_moves': len(restored), 'restored_digons': sum(move.kind == 'digon' for move in restored),
            'next_move': left - 1 if blocked else None, 'blocked_reason': CLOSED_ROTATION if blocked else None,
            'rules': dict(sorted(state.rules.items())),
            'certified': not result.open_steps, 'open_steps': [i + 1 for i in result.open_steps],
            'edge_colors': [(edge, state.colors[edge]) for edge, _, _ in reached.edges]}
