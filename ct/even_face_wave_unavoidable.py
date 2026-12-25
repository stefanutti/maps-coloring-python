"""Certified even-face waves on every map, the S12 strategy.

S12 follows S11 with a larger catalogue, which is unavoidable for the maps
without short splitting cuts. On the other maps, when no configuration matches,
it cuts the map in two along such a cut. The trace goes on with one side, closed
by a small piece. The reconstruction colors the other side, closed by a piece
that fits the colors found, and joins the two colorings.
See docs/proof/short_separating_cycles-v1.md.
"""

from collections import deque
from dataclasses import dataclass, field
import logging
from typing import Tuple

from ct_graph_utils import VALID_COLORS
from even_face_wave import WaveState, _darts, face_changes
from even_face_wave_certified import CertifiedReduction, CertifiedResult, ConfigurationState, rebuild, theta_colors
from even_face_wave_local import LocalMove
from reducible_configurations import extends_inside, large_catalogue, large_patterns, patterns
from short_cuts import (CLOSINGS, close_side, closing_words, find_splitting_cut, normalized, outward_darts,
                        seen_from_other_side)


logger = logging.getLogger(__name__)
MODE = 'unavoidable'


@dataclass(frozen=True)
class Split:
    """The side of a cut that leaves the trace, colored during the reconstruction."""
    # The edges of the cut in cyclic order, as darts that leave the side of the trace.
    outward: Tuple[int, ...]
    side: frozenset
    closing: str


@dataclass(frozen=True)
class UnavoidableResult(CertifiedResult):
    """A trace with its splits at the index of their moves."""
    splits: dict = field(default_factory=dict)
    # The counters, which the reconstruction updates while it reduces the other sides.
    stats: dict = field(default_factory=dict)


class UnavoidableReduction(CertifiedReduction):
    """The current map, the trace and the counters of one S12 reduction."""
    label = 'S12'

    def __init__(self, initial, stats):
        super().__init__(initial, stats)
        self.splits = {}

    def catalogue(self):
        yield from patterns().items()
        for ring in large_catalogue():
            yield ring, large_patterns(ring)

    def uncovered_step(self):
        state = self.current.state()
        found = find_splitting_cut(state)
        if found is None:
            # Steinberger's theorem excludes this case.
            super().uncovered_step()
        else:
            self.split(state, *found)

    def split(self, before, cut, side):
        """Replace the smaller side of a cut by the first closing for its size."""
        closing = CLOSINGS[len(cut)][0]
        kept = frozenset(vertex for _, *ends in before.edges for vertex in ends if vertex not in side)
        outward = outward_darts(before, cut, kept)
        after, created = close_side(before, kept, outward, closing)
        removed = tuple(edge for edge in before.edges if edge[1] in side or edge[2] in side)
        self.splits[len(self.moves)] = Split(outward, side, closing.name)
        self.moves.append(LocalMove('split', self.current.position(self.current.adjacency.face_of[outward[0]]),
                                    tuple(map(abs, outward)), tuple(sorted(side, key=self.order.get)), removed, created,
                                    face_changes(before.g_faces, after.g_faces), False, after.vertex_count, after.next_edge_id))
        self.follow(after)
        stat = f'SELECT-S12-SPLIT-{len(cut)}'
        self.stats[stat] = self.stats.get(stat, 0) + 1
        logger.info('S12 step %s: %s (vertices of the sides: %s and %s, closing: %s, faces left: %s)',
                    len(self.moves), stat, len(kept), len(side), closing.name, self.current.face_count)


def reduce_to_theta_unavoidable(g_faces, stats=None):
    """Reduce to Theta with proven inverses only, splitting the map where no configuration matches.

    The optional dictionary receives the SELECT-S12-* and S12-MAX-FACE counters,
    also for the sides that the reconstruction reduces.
    """
    return _reduce(WaveState.from_faces(g_faces), {} if stats is None else stats)


def _reduce(initial, stats):
    reduction = UnavoidableReduction(initial, stats)
    reduction.run()
    moves = tuple(reduction.moves)
    return UnavoidableResult('SUCCESS', 'theta', MODE, initial, reduction.current.state(), moves, (),
                             certificates=tuple(reduction.certificates.get(i) for i in range(len(moves))),
                             open_steps=tuple(reduction.open_steps), splits=reduction.splits, stats=stats)


class SplitState(ConfigurationState):
    """A Tait coloring that can also take back the other side of a cut."""

    def __init__(self, edges, colors):
        super().__init__(edges, colors)
        self.sides = []

    def restore_last(self, result, left):
        if left - 1 in result.splits:
            return int(self.restore_split(result.moves[left - 1], result.splits[left - 1], left, result.stats))
        return super().restore_last(result, left)

    def restore_split(self, move, split, step, stats):
        """Color the other side of a cut and join the two colorings.

        Switches on this side reach a set of words that contains all the words
        of a closing. Any coloring of the other side with that closing fits.
        """
        saved = dict(self.colors)
        self.expand(move.removed_edges, move.created)
        darts = _darts(move.removed_edges)
        terminals = [abs(dart) for dart in split.outward]
        closing, reached = self._choose_closing([darts[dart][1] for dart in split.outward], terminals)
        outward = tuple(-dart for dart in seen_from_other_side(split.outward))
        # The step removed every edge and every face that meets the side.
        around = WaveState(move.removed_edges, tuple(face for _, face in move.face_changes[0]),
                           next_edge_id=move.next_edge_id - len(move.created))
        closed, created = close_side(around, split.side, outward, closing)
        logger.info('S12 split at step %s: coloring the other side (%s vertices, closing: %s)',
                    step, closed.vertex_count, closing.name)
        result = _reduce(closed, stats)
        report = reconstruct_tait_unavoidable(result)
        self.sides.append({'step': step, 'edges': terminals, 'vertices': len(split.side), 'closing': split.closing,
                           'other_closing': closing.name, 'moves': len(result.moves),
                           **{key: report[key] for key in ('status', 'certified', 'open_steps', 'splits')}})
        restored = report['status'] == 'SUCCESS'
        if restored:
            colors = dict(report['edge_colors'])
            for (edge, _, _), path in created:
                colors.update((abs(dart), colors[edge]) for dart in path)
            self._replay(reached[normalized(colors[edge] for edge in terminals)])
            self._join(terminals, colors, [edge for edge, *_ in move.removed_edges if edge not in self.colors])
            for rule, count in report['rules'].items():
                self.rules[rule] = max(self.rules[rule], count) if rule.startswith('longest') else self.rules[rule] + count
            self.rules[f'split_{len(terminals)}'] += 1
        else:
            for record in move.removed_edges:
                self._discard(record)
            for record, _ in move.created:
                self._add(record)
            self.colors = saved
        return restored

    def _choose_closing(self, vertices, terminals):
        """Return a closing whose words can all be reached, and the switches that lead to each word."""
        reached = {}
        for word, switches in self._explore(vertices, terminals):
            reached[word] = switches
            seen = {normalized(seen_from_other_side(known)) for known in reached}
            for closing in CLOSINGS[len(terminals)]:
                if closing_words(len(terminals), closing) <= seen:
                    return closing, reached
        raise ValueError('S12 found no closing for the other side of a cut')

    def _join(self, terminals, colors, region):
        """Copy the colors of the other side, renamed to agree on the cut."""
        names = {colors[edge]: self.colors[edge] for edge in terminals}
        # The colors missing on the cut take the names that are left, in any order.
        unused = (color for color in VALID_COLORS if color not in names.values())
        names.update({color: next(unused) for color in VALID_COLORS if color not in names})
        self.colors.update((edge, names[colors[edge]]) for edge in region)

    def reach_extension(self, certificate, terminals):
        """Search the switches outside a configuration, without a table of levels.

        A word that does not extend has a switch to a lower level, so the
        search meets one that extends. The study script proves that the levels
        exist.
        """
        for word, switches in self._explore(certificate.vertices, terminals):
            if extends_inside(certificate.configuration, word):
                self._replay(switches)
                return len(switches)
        raise ValueError(f'The configuration {certificate.configuration} is not D-reducible')

    def _explore(self, vertices, terminals):
        """Visit in breadth-first order the words that switches outside a region reach.

        Yield each word, up to the names of the colors, with the switches that
        lead to it. The coloring is the initial one at every yield.
        """
        start = normalized(self.colors[edge] for edge in terminals)
        known, pending = {start}, deque([()])
        yield start, ()
        while pending:
            switches = pending.popleft()
            for fixed in VALID_COLORS:
                self._replay(switches)
                packed = sum((VALID_COLORS.index(self.colors[edge]) + 1) << 2 * i for i, edge in enumerate(terminals))
                following = {}
                for mask, pair, paths in self._switches(vertices, terminals, fixed):
                    word = normalized((packed ^ mask) >> 2 * i & 3 for i in range(len(terminals)))
                    if word not in known:
                        known.add(word)
                        following[word] = (*switches, (pair, paths))
                self._replay(reversed(switches))
                for word, longer in following.items():
                    pending.append(longer)
                    yield word, longer

    def _replay(self, switches):
        # A switch is its own inverse.
        for pair, paths in switches:
            for path in paths:
                self._flip(path, pair)


def reconstruct_tait_unavoidable(result):
    """Color Theta and invert an S12 trace, coloring the other side of each split on the way."""
    state = SplitState(result.final.edges, theta_colors(result.final))
    report = rebuild(result, state)
    report['splits'] = state.sides
    report['certified'] = report['certified'] and all(side['certified'] for side in state.sides)
    return report
