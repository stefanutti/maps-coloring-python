"""Classify wave mergers using the three Kempe factors of a colored plane map."""

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
import json
from pathlib import Path

from oracle_cycle_wave import COLOR, Embedding


@dataclass(frozen=True)
class Single:
    kind: str
    forward: bool = True
    flip_loops: tuple[int, ...] = ()


@dataclass(frozen=True)
class Preparation:
    omitted: int
    flip_loops: tuple[int, ...]


class Factor:
    def __init__(self, graph, deleted_color):
        self.cycles, self.owner, self.forward, _, _ = graph.factor(deleted_color)
        self.vertex_index = [0] * len(graph.labels)
        self.dart_index = [-1] * len(graph.origin)
        for loop in self.cycles:
            for i, v in enumerate(loop):
                self.vertex_index[v] = i
                d = self.forward[v]
                self.dart_index[d] = self.dart_index[graph.twin[d]] = i


class WaveEdges:
    def __init__(self, graph):
        self.graph = graph
        self.factors = [Factor(graph, c) for c in COLOR.values()]
        self.colors = [Counter(graph.color[d] for d in ring) for ring in graph.boundaries]
        self.opposite = [[graph.face[graph.twin[d]] for d in ring] for ring in graph.boundaries]
        self.neighbors = [Counter(row) for row in self.opposite]
        self.lengths = [len(ring) for ring in graph.boundaries]
        self.bicolored = [len(c) == 2 for c in self.colors]
        self.outside = []
        for ring in graph.boundaries:
            corners = []
            incoming = graph.twin[ring[-1]]
            for d in ring:
                v = graph.origin[d]
                p = next(p for p in graph.darts[v] if p not in (d, incoming))
                corners.append((v, graph.origin[graph.twin[p]]))
                incoming = graph.twin[d]
            self.outside.append(corners)

    def single_is_safe(self, d):
        g = self.graph
        left, right = g.face[d], g.face[g.twin[d]]
        return left != right and self.neighbors[left][right] == 1

    def single(self, d):
        g = self.graph
        e, r = g.twin[d], g.color[d]
        u, v = g.origin[d], g.origin[e]
        left, right = g.face[d], g.face[e]
        factor = self.factors[r]
        loop_id = factor.owner[u]
        if loop_id != factor.owner[v]:
            return Single('different_loops')
        a, b = self.colors[left][r], self.colors[right][r]
        if a == b == 1:
            return Single('inherited_loop')
        if (2*a, 2*b) != (self.lengths[left], self.lengths[right]):
            return Single('mixed_perimeter')

        start = factor.vertex_index[u]
        size = len(factor.cycles[loop_id])
        reach = (factor.vertex_index[v] - start) % size
        phases = {}
        # A surviving initial dart determines the color of the full smoothed arc.
        for f in (left, right):
            for p in g.boundaries[f]:
                w = g.origin[p]
                color = g.color[p]
                if w in (u, v) or color == r:
                    continue
                owner = factor.owner[w]
                if owner == loop_id and (factor.dart_index[p] - start) % size < reach:
                    color = 3 - r - color
                if owner in phases and phases[owner] != color:
                    return Single('opposite_phases_on_one_loop')
                phases[owner] = color
        assert loop_id in phases
        phases_outside = [c for c in COLOR.values() if c != r]
        flips = {c: tuple(sorted(k for k, phase in phases.items() if k != loop_id and phase != c))
                 for c in phases_outside}
        target = min(phases_outside, key=lambda c: (len(flips[c]), c))
        return Single('aligned_with_matching', target == phases[loop_id], flips[target])

    def edge_labels(self, d):
        g = self.graph
        return [g.labels[g.origin[d]], g.labels[g.origin[g.twin[d]]]]

    def repeated_outside_vertex(self, faces, deleted):
        g = self.graph
        marks = {g.origin[p] for d in deleted for p in (d, g.twin[d])}
        seen = set()
        for f in faces:
            for u, v in self.outside[f]:
                if u not in marks:
                    if v in seen:
                        return True
                    seen.add(v)
        return False

    def preparation(self, faces, deleted):
        g = self.graph
        first = g.color[deleted[0]]
        removed = set(deleted) | {g.twin[d] for d in deleted}
        colors_deleted = {g.color[d] for d in deleted}
        plans = []
        for other in COLOR.values():
            if first == other or colors_deleted - {first, other}:
                continue
            omitted = 3 - first - other
            owner = self.factors[omitted].owner
            switches = {}
            possible = True
            for d in deleted:
                flip = g.color[d] != first
                if switches.setdefault(owner[g.origin[d]], flip) != flip:
                    possible = False
                    break
            if not possible:
                continue
            for f in faces:
                for d in g.boundaries[f]:
                    if d in removed or g.color[d] == omitted:
                        continue
                    flip = g.color[d] == first
                    if switches.setdefault(owner[g.origin[d]], flip) != flip:
                        possible = False
                        break
                if not possible:
                    break
            if possible:
                for phase in (False, True):
                    loops = tuple(sorted(k for k, flip in switches.items() if flip == phase))
                    plans.append(Preparation(omitted, loops))
        if plans:
            return min(plans, key=lambda x: (len(x.flip_loops), x.omitted, x.flip_loops))
        return None

    def choose_single(self, d, allow_preparation):
        analysis = self.single(d)
        if analysis.kind in ('inherited_loop', 'aligned_with_matching') and not analysis.flip_loops:
            return analysis
        if allow_preparation:
            g = self.graph
            prepared = self.preparation((g.face[d], g.face[g.twin[d]]), (d,))
            if prepared is not None and (analysis.kind != 'aligned_with_matching' or
                                         len(prepared.flip_loops) < len(analysis.flip_loops)):
                return prepared
        if analysis.kind == 'aligned_with_matching':
            return analysis
        return None

    def best_start(self, allow_preparation):
        g = self.graph
        options = []
        for d, e in enumerate(g.twin):
            left, right = g.face[d], g.face[e]
            a, b = self.lengths[left], self.lengths[right]
            if d >= e or a % 2 != b % 2 or not self.single_is_safe(d):
                continue
            plan = self.choose_single(d, allow_preparation)
            if plan is not None:
                options.append((max(a, b), min(a, b), -len(plan.flip_loops), -d))
        return -max(options)[-1] if options else None

    def wave_cut_group_sizes(self):
        g = self.graph
        by_dart = {}
        for f, ring in enumerate(g.boundaries):
            if not self.bicolored[f] or len(ring) < 4:
                continue
            missing = 3 - sum(self.colors[f])
            groups = defaultdict(list)
            for d in ring:
                color = g.color[d]
                factor = self.factors[3 - missing - color]
                groups[color, factor.owner[g.origin[d]]].append(d)
            for group in groups.values():
                by_dart.update((d, len(group)) for d in group)
        return by_dart

    def double_candidates(self, w):
        sides = [(d, f) for d, f in zip(self.graph.boundaries[w], self.opposite[w])
                 if f != w and self.lengths[f] % 2 and self.neighbors[w][f] == 1]
        for (d, f), (p, h) in combinations(sides, 2):
            if f != h and h not in self.neighbors[f]:
                yield (w, f, h), (d, p)

    def double_first_switches(self, w, deleted):
        g = self.graph
        d, p = deleted
        color = g.color[d]
        if g.color[p] != color:
            return ()
        ring = g.boundaries[w]
        i = ring.index(d)
        distance = (ring.index(p) - i) % len(ring)
        if distance == 2:
            middle = ring[(i + 1) % len(ring)]
        elif distance == len(ring) - 2:
            middle = ring[(i - 1) % len(ring)]
        else:
            return ()
        owner = self.factors[color].owner
        a, b, c, k = (owner[g.origin[t]] for t in (d, g.twin[d], p, g.twin[p]))
        if a == b or c == k:
            return ()
        through_middle = owner[g.origin[middle]]
        outside = tuple(sorted({a, b, c, k} - {through_middle}))
        return Preparation(color, (through_middle,)), Preparation(color, outside)

    def scan(self, allow_preparation):
        g = self.graph
        counts = Counter()
        examples = {}
        wave_group_sizes = self.wave_cut_group_sizes() if allow_preparation else {}
        largest, largest_kind, largest_exact, largest_preparable = (-1,), None, 0, 0
        for d, e in enumerate(g.twin):
            if d >= e or not self.single_is_safe(d):
                continue
            left, right = g.face[d], g.face[e]
            a, b = self.lengths[left], self.lengths[right]
            if a % 2 != b % 2:
                continue
            counts['single'] += 1
            parity = 'odd' if a % 2 else 'even'
            counts['single_' + parity] += 1
            plan = self.single(d)
            impossible = self.repeated_outside_vertex((left, right), (d,))
            counts['single_repeated_outside_vertex'] += impossible
            rank = (max(a, b), min(a, b), -d)
            if rank > largest:
                largest, largest_kind = rank, plan.kind
            if plan.kind in ('inherited_loop', 'aligned_with_matching'):
                assert not impossible
                largest_exact = max(largest_exact, max(a, b))
            counts['single_' + plan.kind] += 1
            counts['single_' + plan.kind + '_' + parity] += 1
            if plan.flip_loops:
                counts['single_needs_full_switches'] += 1
                counts['full_switches_total'] += len(plan.flip_loops)
            p = self.bicolored[left] + self.bicolored[right]
            active_darts = [s for s in (d, e) if s in wave_group_sizes]
            if active_darts:
                counts['single_from_active_wave'] += len(active_darts)
                counts['single_from_active_wave_closed_group'] += sum(
                    wave_group_sizes[s] == 1 for s in active_darts)
            if p:
                counts['from_bicolored'] += p
                counts['from_bicolored_' + plan.kind] += p
                if plan.flip_loops:
                    counts['from_bicolored_needs_full_switches'] += p
                if p == 2:
                    counts['both_bicolored'] += 1
                    counts['both_bicolored_' + plan.kind] += 1
            tag = (plan.kind + ('_full_switch' if plan.flip_loops else '') +
                   ('_from_bicolored' if p else ''))
            if tag not in examples:
                examples[tag] = {'edge': self.edge_labels(d), 'dart': d, 'faces': [left, right],
                                 'lengths': [a, b], 'color': tuple(COLOR)[g.color[d]],
                                 'extra_swaps': len(plan.flip_loops)}
            if allow_preparation and plan.kind != 'inherited_loop':
                prepared = self.preparation((left, right), (d,))
                if prepared is not None:
                    assert not impossible
                    assert all(wave_group_sizes[s] == 1 for s in active_darts)
                    counts['single_from_active_wave_prepared'] += len(active_darts)
                    counts['single_preparable'] += 1
                    counts['single_preparable_one_switch'] += len(prepared.flip_loops) == 1
                    largest_preparable = max(largest_preparable, max(a, b))
                    if plan.kind != 'aligned_with_matching':
                        counts['single_preparable_extra'] += 1
                        counts['from_bicolored_preparable_extra'] += p
                    if 'single_preparable' not in examples:
                        examples['single_preparable'] = {
                            'edge': self.edge_labels(d), 'dart': d, 'faces': [left, right],
                            'lengths': [a, b], 'color': tuple(COLOR)[g.color[d]],
                            'extra_swaps': len(prepared.flip_loops), 'original': plan.kind}

        if largest_kind is not None:
            counts['largest_fixed_choice_' + largest_kind] += 1
            counts['maps_with_exact_start'] += bool(largest_exact)
            counts['maps_with_exact_start_on_maximum'] += largest_exact == largest[0]
            if allow_preparation:
                counts['maps_with_exact_or_preparable_start_on_maximum'] += (
                    max(largest_exact, largest_preparable) == largest[0])

        for w in range(len(self.lengths)):
            if self.lengths[w] % 2:
                continue
            for faces, (d, p) in self.double_candidates(w):
                _, f, h = faces
                counts['double'] += 1
                impossible = self.repeated_outside_vertex(faces, (d, p))
                counts['double_repeated_outside_vertex'] += impossible
                if self.bicolored[w]:
                    counts['double_from_bicolored'] += 1
                r = g.color[d]
                active_wave = d in wave_group_sizes
                if active_wave:
                    counts['double_from_active_wave_same_color'] += r == g.color[p]
                    counts['double_from_active_wave_two_pair_screen'] += (
                        not impossible and bool(self.double_first_switches(w, (d, p))))
                if allow_preparation and (g.color[p] != r or
                                           (self.colors[w][r], self.colors[f][r], self.colors[h][r]) != (2, 1, 1)):
                    prepared = self.preparation(faces, (d, p))
                    if prepared is not None:
                        assert not impossible and not active_wave
                        kind = 'mixed_color' if g.color[p] != r else 'same_color'
                        counts['double_preparable_' + kind] += 1
                        counts['double_preparable_one_switch'] += len(prepared.flip_loops) == 1
                        tag = 'double_preparable_' + kind
                        if tag not in examples:
                            examples[tag] = {'edges': [self.edge_labels(d), self.edge_labels(p)],
                                             'darts': [d, p], 'faces': [w, f, h],
                                             'lengths': [self.lengths[i] for i in [w, f, h]],
                                             'colors': [tuple(COLOR)[g.color[edge]] for edge in (d, p)],
                                             'extra_swaps': len(prepared.flip_loops)}
                if r != g.color[p]:
                    continue
                counts['double_same_color'] += 1
                factor = self.factors[r]
                u, v, x, y = (g.origin[t] for t in (d, g.twin[d], p, g.twin[p]))
                a, b, c, k = (factor.owner[t] for t in (u, v, x, y))
                if a == b and c == k:
                    counts['double_two_chords'] += 1
                    counts['double_chords_same_loop' if a == c else 'double_chords_different_loops'] += 1
                elif a != b and (a, b) in ((c, k), (k, c)):
                    counts['double_between_same_two_loops'] += 1
                else:
                    counts['double_odd_marks'] += 1
                    continue
                if (self.colors[w][r], self.colors[f][r], self.colors[h][r]) == (2, 1, 1):
                    assert not impossible and not self.bicolored[w]
                    assert a == b == c == k
                    counts['double_inherited_loop'] += 1
                    if 'double_inherited_loop' not in examples:
                        examples['double_inherited_loop'] = {
                            'edges': [self.edge_labels(d), self.edge_labels(p)], 'darts': [d, p],
                            'faces': [w, f, h], 'lengths': [self.lengths[i] for i in [w, f, h]],
                            'color': tuple(COLOR)[r]}
        return counts, examples

    def prepare_graph(self, plan):
        g = self.graph
        factor = self.factors[plan.omitted]
        cycles = set(plan.flip_loops)
        colors = g.color[:]
        for p, color in enumerate(g.color):
            if color != plan.omitted and factor.owner[g.origin[p]] in cycles:
                colors[p] = 3 - plan.omitted - color
        names = tuple(COLOR)
        return Embedding([[(g.labels[g.origin[d]], g.labels[g.origin[g.twin[d]]], names[colors[d]])
                           for d in ring] for ring in g.boundaries])

    def describe_preparation(self, plan):
        names = tuple(COLOR)
        factor = self.factors[plan.omitted]
        return {
            'palette': [name for color, name in enumerate(names) if color != plan.omitted],
            'loops': [{'anchor': self.graph.labels[factor.cycles[k][0]], 'length': len(factor.cycles[k])}
                      for k in plan.flip_loops],
        }

    def double_witness(self, w):
        if not self.bicolored[w] or self.lengths[w] < 4:
            return None
        for faces, deleted in self.double_candidates(w):
            first_options = self.double_first_switches(w, deleted)
            if not first_options or self.repeated_outside_vertex(faces, deleted):
                continue
            for first in first_options:
                prepared = WaveEdges(self.prepare_graph(first))
                second = prepared.preparation(faces, deleted)
                if second is not None:
                    ready = WaveEdges(prepared.prepare_graph(second))
                    final, active = ready.merge_inherited_double(faces, deleted)
                    ring = final.boundaries[active]
                    names = tuple(COLOR)
                    return {
                        'faces': faces, 'lengths': [self.lengths[f] for f in faces],
                        'initial_palette': [names[c] for c in sorted(self.colors[w])],
                        'edges': [self.edge_labels(d) for d in deleted],
                        'deleted_color': names[ready.graph.color[deleted[0]]],
                        'first': self.describe_preparation(first), 'second': prepared.describe_preparation(second),
                        'perimeter': [final.labels[final.origin[d]] for d in ring],
                        'final_palette': [names[c] for c in sorted({final.color[d] for d in ring})],
                    }
        return None

    def merge_inherited_double(self, faces, deleted):
        d, p = deleted
        color = self.graph.color[d]
        assert self.graph.color[p] == color
        assert tuple(self.colors[f][color] for f in faces) == (2, 1, 1)
        # Both selected edges are chords of the outer loop, so they can be shortened in succession.
        intermediate, active = self.merge_single(d, Single('shorten_loop'))
        study = WaveEdges(intermediate)
        edge = self.edge_labels(p)
        p = next(t for t in intermediate.boundaries[active] if study.edge_labels(t) == edge)
        plan = study.single(p)
        assert plan.kind == 'inherited_loop'
        final, active = study.merge_single(p, plan)
        assert len(final.labels) == len(self.graph.labels) - 4
        assert len({final.color[t] for t in final.boundaries[active]}) == 2
        return final, active

    def merge_single(self, d, plan):
        g = self.graph
        twin, colors = g.twin[:], g.color[:]
        e, r = twin[d], colors[d]
        u, v = g.origin[d], g.origin[e]
        factor = self.factors[r]
        loop_id = factor.owner[u]
        alternate = 3 - r
        for loop in plan.flip_loops:
            for w in factor.cycles[loop]:
                p = factor.forward[w]
                colors[p] = colors[twin[p]] = alternate - colors[p]
        a, b = (u, v) if plan.forward else (v, u)
        while a != b:
            p = factor.forward[a]
            colors[p] = colors[twin[p]] = alternate - colors[p]
            a = g.origin[twin[p]]
        for w in (u, v):
            a, b = [twin[p] for p in g.darts[w] if colors[p] != r]
            assert colors[a] == colors[b]
            twin[a], twin[b] = b, a

        active = next(p for p in g.boundaries[g.face[d]] if g.origin[p] not in (u, v))
        remaining = {p for p, w in enumerate(g.origin) if w not in (u, v)}
        faces, new_active = [], None
        names = tuple(COLOR)
        while remaining:
            first = next(iter(remaining))
            p, ring = first, []
            while p in remaining:
                remaining.remove(p)
                ring.append((g.labels[g.origin[p]], g.labels[g.origin[twin[p]]], names[colors[p]]))
                if p == active:
                    new_active = len(faces)
                p = g.rotation[twin[p]]
            assert p == first
            faces.append(ring)
        assert new_active is not None and len(faces) == len(g.boundaries) - 1
        return Embedding(faces), new_active


def follow_wave(graph, start, limit, allow_preparation):
    d, path = start, []
    while d is not None and len(path) < limit:
        study = WaveEdges(graph)
        plan = study.choose_single(d, allow_preparation)
        assert plan is not None
        step = {'edge': study.edge_labels(d), 'color': tuple(COLOR)[graph.color[d]],
                'kind': plan.kind if isinstance(plan, Single) else 'prepared_loop',
                'full_swaps': len(plan.flip_loops)}
        if isinstance(plan, Preparation):
            study = WaveEdges(study.prepare_graph(plan))
            plan = study.single(d)
            assert plan.kind == 'inherited_loop'
            step['color_after_preparation'] = tuple(COLOR)[study.graph.color[d]]
        graph, active = study.merge_single(d, plan)
        perimeter = graph.boundaries[active]
        palette = sorted({tuple(COLOR)[graph.color[p]] for p in perimeter})
        assert len(palette) == 2
        path.append({**step, 'perimeter': len(perimeter), 'palette': palette})
        if len(perimeter) == 2:
            break
        study = WaveEdges(graph)
        candidates = []
        for p in perimeter:
            if not study.single_is_safe(p):
                continue
            analysis = study.choose_single(p, allow_preparation)
            if analysis is not None:
                candidates.append((study.lengths[graph.face[graph.twin[p]]], -len(analysis.flip_loops), -p))
        d = -max(candidates)[-1] if candidates else None
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--first', type=int, default=1)
    parser.add_argument('--last', type=int)
    parser.add_argument('--wave', type=int, default=0, help='Also follow one bicolored wave per map, up to this limit')
    parser.add_argument('--preparation', action='store_true', help='Test full switches on one original Kempe factor')
    parser.add_argument('--two-pair-face', type=int, help='Try a prepared double merger from this zero-based face')
    args = parser.parse_args()
    if args.first < 1 or (args.last is not None and args.last < args.first) or args.wave < 0:
        parser.error('Invalid map interval or wave length')
    if args.two_pair_face is not None and args.two_pair_face < 0:
        parser.error('Face index must be nonnegative')
    totals = Counter()
    with args.input.open() as stream:
        for number, line in enumerate(stream, 1):
            if args.last is not None and number > args.last:
                break
            if number < args.first:
                continue
            graph = Embedding(json.loads(line))
            study = WaveEdges(graph)
            counts, examples = study.scan(args.preparation)
            result = {'map': number, 'faces': len(graph.boundaries), 'counts': counts, 'examples': examples}
            if args.wave:
                start = study.best_start(allow_preparation=args.preparation)
                result['wave'] = follow_wave(graph, start, args.wave, args.preparation)
            if args.two_pair_face is not None:
                if args.two_pair_face >= len(graph.boundaries):
                    parser.error(f'Face index is out of range on map {number}')
                result['two_pair_double'] = study.double_witness(args.two_pair_face)
            totals.update(counts)
            print(json.dumps(result), flush=True)
    print(json.dumps({'totals': dict(totals)}))


if __name__ == '__main__':
    main()
