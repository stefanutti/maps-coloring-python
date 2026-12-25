"""Even-face waves inside D-reducible configurations with their Tait inverse, the S11 strategy.

S11 follows S10 on faces below five. When every face has at least five sides, it
deletes a pentagon side inside a configuration of the catalogue. Such a step is
inverted for every Tait coloring of the smaller graph, with no rotation and no
inner switch. Without a match S11 falls back on the open pentagon step of S10
and reports it, because its inverse is not guaranteed. S12 derives from the
classes of this module.

A step reads and changes only the faces around it, and the reconstruction
follows a Kempe chain only when the colors do not already fit.
See docs/proof/certified_even_waves-v1.md.
"""

from collections import deque
from dataclasses import dataclass, replace
import heapq
from itertools import islice
import logging
from typing import Tuple

from ct_graph_utils import VALID_COLORS, is_well_colored
from even_face_wave import Result, WaveState, _FaceAdjacency, _darts
from even_face_wave_local import LocalMap, replay
from even_face_wave_reducible import (CLOSED_ROTATION, TaitState, _keeps_wave_even, _rotated, _select_pentagon_step,
                                      _select_side, reinsert)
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


class Matches:
    """The even pentagon steps inside the configurations of one ring size, in the order of preference.

    Ties follow S10: the smaller sum of the side faces, the longer neighbor and
    then the input order of the vertices. After a step only the pentagons near
    the changed faces are matched again. A match that has disappeared stays in
    the queue until it comes first.
    """

    def __init__(self, by_length):
        self.by_length = by_length
        found = [pattern for candidates in by_length.values() for pattern in candidates]
        self.radius = max((pattern.radius for pattern in found), default=0)
        self.longest = max((max(pattern.lengths) for pattern in found), default=0)
        self.queue = []
        self.read = 0

    def first(self, current):
        """Return the pattern and the matched faces of the best step, or None."""
        self._update(current)
        found = None
        while self.queue and found is None:
            key, dart = self.queue[0]
            match = self._match(current, dart)
            if match is None:
                heapq.heappop(self.queue)
            elif match[0] != key:
                heapq.heapreplace(self.queue, (match[0], dart))
            else:
                found = match[1:]
        return found

    def _match(self, current, dart):
        """Try the patterns on one side of a pentagon. Return the preference, the pattern and the matched faces."""
        faces, face_of = current.g_faces, current.adjacency.face_of
        index = face_of.get(dart)
        if index is not None and len(faces[index]) == 5:
            neighbor = face_of[-dart]
            candidates = self.by_length.get(len(faces[neighbor]), ())
            position = faces[index].index(dart) if candidates else None
            for pattern in candidates:
                placed = pattern.place(faces, face_of, index, position)
                if placed is not None:
                    ends = faces[index][position - 1], faces[index][(position + 1) % 5]
                    return ((sum(len(faces[face_of[-side]]) for side in ends), -len(faces[neighbor]),
                             current.rank(dart), current.places[index]), pattern, placed)
        return None

    def _update(self, current):
        """Match the pentagons near the faces that changed since the last call."""
        faces, face_of = current.g_faces, current.adjacency.face_of
        changed = {index for index in current.changed[self.read:] if faces[index] is not None}
        self.read = len(current.changed)
        # A long face lies in no configuration, but its length counts in the preference of its neighbors.
        border = {index for index in changed if len(faces[index]) <= self.longest}
        near = border | {face_of[-dart] for index in changed - border for dart in faces[index]}
        reached = set(border)
        for _ in range(self.radius):
            border = {face_of[-dart] for index in border if len(faces[index]) <= self.longest for dart in faces[index]} - reached
            reached |= border
        for index in near | reached:
            if len(faces[index]) == 5:
                for dart in faces[index]:
                    match = self._match(current, dart)
                    if match is not None:
                        heapq.heappush(self.queue, (match[0], dart))


class CertifiedReduction:
    """The current map, the trace and the counters of one S11 reduction."""
    label = 'S11'

    def __init__(self, initial, stats):
        self.initial = initial
        self.stats = stats
        self.moves = []
        self.certificates = {}
        self.open_steps = []
        self.order = {}
        darts = _darts(initial.edges)
        for face in initial.g_faces:
            for dart in face:
                self.order.setdefault(darts[dart][0], len(self.order))
        self.follow(initial)

    def follow(self, state):
        """Go on with the reduction from a whole state."""
        self.current = LocalMap(state, self.order)
        self.matches = {}

    def catalogue(self):
        """List the patterns of each ring size, in the order in which they are tried."""
        return patterns().items()

    def close_wave(self):
        # The active face lost its parity or gives way to a new wave.
        if self.current.wave is not None:
            self.current.wave = None
            self.moves[-1] = replace(self.moves[-1], wave_after=None, wave_length=0)

    def apply(self, stat, kind, dart, note=''):
        current = self.current
        first, second = (len(current.g_faces[current.adjacency.face_of[d]]) for d in (dart, -dart))
        merged = first + second - 4
        ends = current.darts[dart]
        self.moves.append(current.merge(kind, dart))
        self.stats[stat] = self.stats.get(stat, 0) + 1
        longest = f'{self.label}-MAX-FACE'
        self.stats[longest] = max(self.stats.get(longest, 0), merged)
        logger.info('%s step %s: %s edge %s (case: %s, %s -> %s, %sfaces left: %s)',
                    self.label, len(self.moves), stat, ends, first, second, merged, note, current.face_count)

    def small_face_step(self, index):
        current = self.current
        dart = _select_side(current.g_faces, current.adjacency, index, current.rank)
        if not _keeps_wave_even(current, current.adjacency, index, dart):
            self.close_wave()
        length = len(current.g_faces[index])
        self.apply(f'SELECT-{self.label}-F{length}', 'digon' if length == 2 else 'single', dart)

    def pentagon_step(self):
        """Start a wave inside a configuration, when there is one."""
        self.close_wave()
        match = self.best_match()
        if match is None:
            self.uncovered_step()
        else:
            self.certified_step(*match)

    def best_match(self):
        """Return the smallest ring size with a match, the pattern and the matched faces, or None."""
        for ring, by_length in self.catalogue():
            if ring not in self.matches:
                self.matches[ring] = Matches(by_length)
            match = self.matches[ring].first(self.current)
            if match is not None:
                return ring, *match
        return None

    def certified_step(self, ring, pattern, placed):
        faces = self.current.g_faces
        index, position = placed[0]
        certificate = Certificate(pattern.configuration, 2 if pattern.hexagon else 1,
                                  frozenset(abs(d) for i, _ in placed for d in faces[i]),
                                  tuple(pattern.outgoing_vertices(faces, placed, self.current.darts)))
        self.even_step(f'SELECT-{self.label}-RING-{ring}', faces[index][position],
                       placed[pattern.hexagon][0] if pattern.hexagon else None,
                       f"configuration: {'-'.join(map(str, sorted(pattern.lengths)))}, ")
        self.certificates[len(self.moves) - 1] = certificate

    def uncovered_step(self):
        """Take the open step of S10 on a map without any configuration. It reads the whole map."""
        faces = self.current.state().g_faces
        _, _, dart, hexagon = _select_pentagon_step(faces, _FaceAdjacency(faces), self.current.rank)
        self.open_steps.append(len(self.moves))
        logger.warning('%s step %s has no configuration in the catalogue: its inverse is not guaranteed',
                       self.label, len(self.moves) + 1)
        self.even_step(f'SELECT-{self.label}-F5-OPEN', dart,
                       None if hexagon is None else self.current.adjacency.face_of[faces[hexagon][0]])

    def even_step(self, stat, dart, hexagon, note=''):
        """Merge a pentagon with one neighbor, or with two when the first is even."""
        if hexagon is None:
            self.apply(stat, 'start', dart, note)
        else:
            # The hexagon loses the common vertex. It is then a pentagon and
            # meets the merged face along a single replacement edge.
            faces, face_of = self.current.g_faces, self.current.adjacency.face_of
            (between,) = {abs(d) for d in faces[face_of[dart]]} & {abs(d) for d in faces[hexagon]}
            self.apply(stat, 'single', dart, note)
            edge = next(edge_id for (edge_id, _, _), path in self.moves[-1].created if between in map(abs, path))
            self.apply(f'SELECT-{self.label}-F5-HEXAGON', 'start', min((edge, -edge), key=lambda d: len(faces[face_of[d]])))

    def run(self):
        while self.current.vertices_left > 2:
            small = self.current.smallest_face()
            if small is None:
                self.pentagon_step()
            else:
                self.small_face_step(small)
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
    return CertifiedResult('SUCCESS', 'theta', MODE, reduction.initial, reduction.current.state(), moves, (),
                           certificates=tuple(reduction.certificates.get(i) for i in range(len(moves))),
                           open_steps=tuple(reduction.open_steps))


class ConfigurationState(TaitState):
    """A Tait coloring that can also refill a D-reducible configuration."""

    def restore_last(self, result, left):
        """Undo the last merger of a trace, or its last certified step.

        Return the number of mergers undone, 0 when the merger is blocked.
        """
        move, certificate = result.moves[left - 1], result.certificates[left - 1]
        if certificate is not None:
            self.restore_step(result.moves[left - certificate.moves:left], certificate)
            undone = certificate.moves
        elif len(move.boundary) < 5:
            self.restore_small_face(move)
            undone = 1
        else:
            undone = int(self.restore_open_step(move))
        return undone

    def restore_small_face(self, move):
        """Color a face below five again. Only a quadrilateral can need a switch, and one is enough."""
        kind = {2: 'digon', 3: 'triangle', 4: 'quadrilateral'}[len(move.boundary)]
        region, vertices = self._reopen(move, move.boundary)
        for edge in region:
            self.colors.pop(edge, None)
        rule = 'direct'
        if not self.fill(region):
            # The outgoing colors alternate, so two chains in these colors end here.
            terminals = self._terminals(vertices, region)
            (fixed,) = set(VALID_COLORS) - {self.colors[edge] for edge in terminals}
            ((_, pair, paths),) = self._switches(vertices, terminals, fixed)
            self._flip(paths[0], pair)
            rule = 'one_switch'
            if not self.fill(region):
                raise ValueError('A quadrilateral could not be recolored after the switch')
        self.rules[f'{kind}_{rule}'] += 1

    def restore_open_step(self, move):
        """Undo an open pentagon step with the rules of S10, or leave the coloring unchanged when it is blocked."""
        (deleted,) = move.selected
        face = move.boundary
        region = self._reopen(move, _rotated(face, deleted if deleted in face else -deleted))
        # The Birkhoff diamond is in the catalogue, so it never surrounds an open step.
        restored = reinsert(self, deleted, len(face), lambda: region, lambda: None)
        if not restored:
            self.contract(move.removed_edges, move.created)
        return restored

    def _reopen(self, move, face):
        """Restore the edges of one merger. Return the edges of a face and its vertices in cyclic order."""
        self.expand(move.removed_edges, move.created)
        return {abs(dart) for dart in face}, [self.ends[abs(dart)][dart < 0] for dart in face]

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
            options = []
            for fixed in VALID_COLORS:
                # The other colors cannot do better than a word that extends.
                if all(levels[word ^ mask] for mask, _, _ in options):
                    options += self._switches(certificate.vertices, terminals, fixed)
            mask, pair, paths = min(options, key=lambda option: levels[word ^ option[0]])
            if levels[word ^ mask] >= levels[word]:
                raise ValueError('S11 found no switch to a lower level')
            for path in paths:
                self._flip(path, pair)
            word ^= mask
            rounds += 1
        return rounds

    def _switches(self, vertices, terminals, fixed):
        """List the switches of chains in the colors other than the fixed one, without the longest chain.

        Up to the names of the two colors, a switch that includes the longest
        chain has the same effect on the outgoing edges as the switch of all
        the chains that it leaves out.
        """
        pair = tuple(color for color in VALID_COLORS if color != fixed)
        digit = VALID_COLORS.index(fixed) + 1
        switches = [(0, pair, [])]
        for i, j, path in self._shorter_chains(vertices, terminals, fixed):
            mask = digit << 2 * i | digit << 2 * j
            switches += [(other ^ mask, pair, paths + [path]) for other, _, paths in switches]
        return switches[1:]

    def _shorter_chains(self, vertices, terminals, fixed):
        """Follow the chains without the fixed color from all their ends, one edge at a time.

        Stop when a single chain is left. Its length does not count, although
        it can cross the whole map. Return the ends and the edges of the others.
        """
        waiting = deque(i for i, edge in enumerate(terminals) if self.colors[edge] != fixed)
        following = {i: (vertices[i], terminals[i]) for i in waiting}
        paths = {i: [] for i in waiting}
        first, chains = {}, []
        while len(waiting) > 2:
            i = waiting.popleft()
            vertex, edge = following[i]
            j = first.setdefault(edge, i)
            if j == i:
                paths[i].append(edge)
                u, v = self.ends[edge]
                vertex = v if vertex == u else u
                following[i] = vertex, next((other for other in self.at[vertex] if other != edge
                                             and self.colors.get(other, fixed) != fixed), None)
                waiting.append(i)
            else:
                # The two ends of a chain have met.
                waiting.remove(j)
                chains.append((i, j, paths[i] + paths[j]))
        return chains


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
    reached = next(islice(replay(result.initial, result.moves), left, None)) if blocked else result.initial
    if not is_well_colored(reached.graph(state.colors)):
        raise ValueError('The reconstruction produced an invalid Tait coloring')
    restored = result.moves[left:]
    return {'status': 'PARTIAL' if blocked and restored else 'NOT_VERIFIED' if blocked else 'SUCCESS',
            'restored_moves': len(restored), 'restored_digons': sum(move.kind == 'digon' for move in restored),
            'next_move': left - 1 if blocked else None, 'blocked_reason': CLOSED_ROTATION if blocked else None,
            'rules': dict(sorted(state.rules.items())),
            'certified': not result.open_steps, 'open_steps': [i + 1 for i in result.open_steps],
            'edge_colors': [(edge, state.colors[edge]) for edge, _, _ in reached.edges]}
