"""Compare blind primal starts and reduce whole small faces and Birkhoff diamonds."""

import argparse
from collections import Counter
from dataclasses import dataclass
from heapq import heapify, heappop, heappush
import json
from pathlib import Path
from statistics import median
from typing import Optional

import birkhoff_primal_patch as birkhoff
from factor_guided_trace import Factor, blind_matching, build_trace, improve
from parity_factor_trace import FactorTrace
from rooted_theta_ears import PlaneMap, open_ears, original_colors, remove_edge, theta_seed


POSITIVE_CORNERS = ((5, 5, 5), (5, 5, 6), (5, 5, 7), (5, 6, 6),
                    (5, 5, 8), (5, 5, 9), (5, 6, 7))


@dataclass
class Patch:
    edges: tuple
    legs: tuple
    template: Optional[birkhoff.Template] = None

    def lift(self, graph, twin, colors, *, probe=False, adaptive=False):
        if self.template is None:
            partial = 0
            sums = []
            for d, e in self.legs:
                colors[d] = colors[e]
                partial ^= colors[e]
                sums.append(partial)
            assert partial == 0
            seed = next(c for c in birkhoff.COLORS if c not in sums)
            for (d, e), value in zip(self.edges, sums):
                colors[d] = colors[e] = seed ^ value
            rounds, visits = 0, 0
        else:
            rounds, visits = birkhoff.lift(graph, twin, colors, self.edges, self.legs,
                                          self.template, probe=probe, adaptive=adaptive)
        for d, e in self.edges + self.legs:
            twin[d], twin[e] = e, d
        return rounds, visits


class LiveFaces:
    """Index the facial orbits of the current primal rotation and edge involution."""

    def __init__(self, graph, twin=None):
        self.graph = graph
        self.twin = graph.twin[:] if twin is None else twin
        self.owner = [-1] * len(self.twin)
        self.faces = {}
        for start, e in enumerate(self.twin):
            if e >= 0 and self.owner[start] == -1:
                ring = set()
                d = start
                while d not in ring:
                    ring.add(d)
                    self.owner[d] = start
                    d = graph.rotation[self.twin[d]]
                assert d == start
                self.faces[start] = ring
        self.smallest = [(len(ring), f) for f, ring in self.faces.items()]
        heapify(self.smallest)

    def ring(self, face):
        start = min(self.faces[face])
        out = [start]
        d = self.graph.rotation[self.twin[start]]
        while d != start:
            out.append(d)
            d = self.graph.rotation[self.twin[d]]
        assert len(out) == len(self.faces[face])
        return out

    def shortest(self):
        while True:
            size, f = self.smallest[0]
            if len(self.faces.get(f, ())) == size:
                return size, f
            heappop(self.smallest)

    def shares_edge(self, a, b, skip=-1):
        if len(self.faces[a]) > len(self.faces[b]):
            a, b = b, a
        return any(d != skip and self.twin[d] != skip and self.owner[self.twin[d]] == b
                   for d in self.faces[a])

    def safe(self, d):
        a, b = self.owner[d], self.owner[self.twin[d]]
        return not self.shares_edge(a, b, d)

    def delete(self, d):
        e = self.twin[d]
        a, b = self.owner[d], self.owner[e]
        assert a != b
        if len(self.faces[a]) < len(self.faces[b]):
            a, b = b, a
        self.faces[a].update(self.faces[b])
        for slot in self.faces.pop(b):
            self.owner[slot] = a
        changed = set()
        for edge in (d, e):
            for slot in self.graph.darts[self.graph.origin[edge]]:
                f = self.owner[slot]
                self.faces[f].remove(slot)
                self.owner[slot] = -1
                changed.add(f)
        for f in changed:
            heappush(self.smallest, (len(self.faces[f]), f))
        return remove_edge(self.graph, self.twin, d)

    def exterior(self, vertices, internal):
        return tuple((d, self.twin[d]) for u in vertices
                     for d in self.graph.darts[u] if d not in internal)

    def clean_small_faces(self):
        removed = []
        while len(self.faces) > 3:
            size, f = self.shortest()
            if size > 4:
                break
            ring = self.ring(f)
            edges = tuple((d, self.twin[d]) for d in ring)
            internal = {d for edge in edges for d in edge}
            legs = self.exterior((self.graph.origin[d] for d in ring), internal)
            assert len(legs) == size
            if size < 4:
                assert self.safe(ring[0])
                self.delete(ring[0])
            else:
                neighbors = [self.owner[self.twin[d]] for d in ring]
                i = next(i for i in range(2) if neighbors[i] != neighbors[i + 2]
                         and not self.shares_edge(neighbors[i], neighbors[i + 2]))
                assert self.safe(ring[i])
                self.delete(ring[i])
                assert self.safe(ring[i + 2])
                self.delete(ring[i + 2])
            removed.append(Patch(edges, legs))
        return removed

    def snapshot(self):
        origin = self.graph.origin
        rings = [self.ring(f) for f in sorted(self.faces)]
        graph = PlaneMap([[(origin[d], origin[self.twin[d]]) for d in ring] for ring in rings])
        return graph, [d for ring in rings for d in ring]

    def diamond(self, d, hexagons):
        """Recognize the four faces at a central edge, then check the whole disk."""
        graph, twin, face = self.graph, self.twin, self.owner
        e = twin[d]
        a, b = face[d], face[e]
        sizes = (len(self.faces[a]), len(self.faces[b]))
        if sizes == (5, 5):
            template = birkhoff.DIAMOND
        elif hexagons and sizes in ((5, 6), (6, 5)):
            template = birkhoff.HEXAGON_A if sizes == (6, 5) else birkhoff.HEXAGON_B
        else:
            return None
        x, y = graph.origin[d], graph.origin[e]
        c, k = (next(face[q] for q in graph.darts[u] if face[q] not in (a, b))
                for u in (x, y))
        region = {a, b, c, k}
        if len(region) != 4 or len(self.faces[c]) != 5 or len(self.faces[k]) != 5:
            return None
        exterior = {graph.origin[q]: q for f in region for q in self.faces[f]
                    if face[twin[q]] not in region}
        if len(exterior) != template.boundary:
            return None
        neighbors = {graph.origin[twin[q]] for q in graph.darts[x] if q != d}
        starts = [u for u in neighbors if u in exterior and face[exterior[u]] == c]
        if len(starts) != 1:
            return None
        u = starts[0]
        vertices = []
        for _ in range(template.boundary):
            if u not in exterior or u in vertices:
                return None
            vertices.append(u)
            u = graph.origin[twin[exterior[u]]]
        if u != starts[0] or x in vertices or y in vertices:
            return None
        vertices.extend((x, y))
        edges = []
        for v, w in template.edges:
            q = next((q for q in graph.darts[vertices[v]] if graph.origin[twin[q]] == vertices[w]), -1)
            if q == -1 or face[q] not in region and face[twin[q]] not in region:
                return None
            edges.append((q, twin[q]))
        legs = self.exterior((vertices[i] for i in template.ports),
                             {q for edge in edges for q in edge})
        if len(legs) != len(template.ports) or any(graph.origin[e] in vertices for _, e in legs):
            return None
        return Patch(tuple(edges), legs, template)

    def diamonds(self, hexagons=False):
        for _, ring in sorted(self.faces.items()):
            if len(ring) == 5 or hexagons and len(ring) == 6:
                for d in sorted(ring):
                    if d < self.twin[d]:
                        patch = self.diamond(d, hexagons)
                        if patch is not None:
                            yield d, patch

    def cap(self, patch, *, prefer_low_rank=False):
        """Try each planar cap, in the rotation induced by the patch boundary."""
        twin = self.twin[:]
        for d, e in patch.edges:
            twin[d] = twin[e] = -1
        for d, _ in patch.legs:
            twin[d] = -1
        x = self.graph.origin[patch.edges[patch.template.boundary][0]]
        first = self.graph.darts[x][0]
        second = self.graph.rotation[first]
        center = (first, self.graph.rotation[second], second)
        caps = (birkhoff.caps_by_rank(patch.template) if prefer_low_rank else
                birkhoff.caps(len(patch.legs)))
        for triple, pairing in caps:
            for i, d in zip(triple, center):
                e = patch.legs[i][1]
                twin[d], twin[e] = e, d
            for i, j in pairing:
                a, b = patch.legs[i][1], patch.legs[j][1]
                twin[a], twin[b] = b, a
            try:
                self.graph.verify(twin, 2 * len(self.faces) - 16)
            except AssertionError:
                continue
            return LiveFaces(self.graph, twin)
        return None


def ear_prefix(graph, anchor, cycles=None):
    if cycles is None:
        cycles = graph.facial_cycles(anchor)
    keep, _, _ = theta_seed(graph, cycles)
    ears = open_ears(graph, keep)
    factor = FactorTrace(graph)
    twin = graph.twin[:]
    for d, e in reversed(ears):
        assert twin[d] == e
        factor.on_step(*remove_edge(graph, twin, d))
        if factor.conflict:
            break
    return factor_result(factor)


def factor_result(factor):
    colors = factor.finish()
    result = {'steps': factor.steps, 'result': factor.conflict or 'colored'}
    if colors is not None:
        result['colors'] = colors
    return result


def ordinary_prefix(graph, policy):
    live = LiveFaces(graph)
    factor = FactorTrace(graph)
    while len(live.faces) > 3 and not factor.conflict:
        sizes = {f: len(ring) for f, ring in live.faces.items()}
        sign = -1 if policy == 'largest' else 1
        chosen = None
        for f in sorted(sizes, key=lambda f: (sign * sizes[f], f)):
            if policy == 'ocean' and sizes[f] > 2:
                order = sorted(live.faces[f], key=lambda d: (-sizes[live.owner[live.twin[d]]], d))
            else:
                order = sorted(live.faces[f])
            chosen = next((d for d in order if live.safe(d)), None)
            if chosen is not None:
                break
        assert chosen is not None
        factor.on_step(*live.delete(chosen))
    return factor_result(factor)


def even_cycle_start(graph):
    """Use the boundary of two adjacent pentagons, or an even face if available."""
    for ring in graph.boundaries:
        if len(ring) != 5:
            continue
        for i, d in enumerate(ring):
            a = graph.twin[d]
            other = graph.boundaries[graph.face[a]]
            if len(other) == 5 and sum(graph.face[graph.twin[q]] == graph.face[a] for q in ring) == 1:
                j = other.index(a)
                tail = ring[i + 1:] + ring[:i]
                union = tail + other[j + 1:] + other[:j]
                return tail[0], (ring, union), 'two_pentagons'
    even = max((ring for ring in graph.boundaries if len(ring) % 2 == 0), key=len, default=None)
    if even is not None:
        return even[0], graph.facial_cycles(even[0]), 'even_face'
    d = graph.choose_edge(None)
    return d, graph.facial_cycles(d), 'default'


def positive_anchor(graph):
    best = None
    for incident in graph.darts:
        sizes = tuple(sorted(len(graph.boundaries[graph.face[d]]) for d in incident))
        if sizes in POSITIVE_CORNERS:
            d = min(incident, key=lambda d: (len(graph.boundaries[graph.face[d]]), d))
            key = (POSITIVE_CORNERS.index(sizes), d)
            if best is None or key < best:
                best = key
    assert best is not None
    return best[1]


def trace_comparison(graph, oracle):
    first = graph.choose_edge(None)
    small = min(graph.boundaries, key=len)[0]
    large = max(graph.boundaries, key=len)[0]
    d, cycles, kind = even_cycle_start(graph)
    results = {'ears_label': ear_prefix(graph, first), 'ears_small': ear_prefix(graph, small),
               'ears_large': ear_prefix(graph, large), 'ears_even': ear_prefix(graph, d, cycles),
               'del_small': ordinary_prefix(graph, 'smallest'),
               'del_ocean': ordinary_prefix(graph, 'ocean'),
               'del_large': ordinary_prefix(graph, 'largest')}
    live = LiveFaces(graph)
    removed = live.clean_small_faces()
    core, slots = live.snapshot()
    stats = {'clean': dict(Counter(len(p.edges) for p in removed)), 'core_faces': len(live.faces),
             'even_start': kind}
    if len(live.faces) > 3:
        results['core_small'] = ear_prefix(core, min(core.boundaries, key=len)[0])
        results['core_positive'] = ear_prefix(core, positive_anchor(core))
        diamonds = LiveFaces(core).diamonds()
        diamond = next(diamonds, None)
        stats['core_diamonds'] = 0 if diamond is None else 1 + sum(1 for _ in diamonds)
        if diamond is not None:
            results['core_diamond'] = ear_prefix(core, diamond[0])
    else:
        validate_lift(graph, live, removed, theta_colors(live))
    for key, result in results.items():
        colors = result.pop('colors', None)
        if key.startswith('core_') and colors is not None:
            validate_lift(graph, live, removed, dict(zip(slots, colors)))
    if oracle is not None:
        colors, palette = oracle
        factor = Factor(graph, bytearray(c == palette[0] for c in colors))
        result = build_trace(factor, factor.owner[graph.origin[first]], 0)
        results['oracle_factor'] = {'steps': result['steps'], 'result': result['result']}
    return {'starts': results, **stats}


def validate_lift(graph, live, removed, known, *, probe=False, adaptive=False, include_colors=False):
    colors = [0] * len(graph.twin)
    for d, c in known.items():
        colors[d] = c
    twin = live.twin[:]
    kempe = [patch.lift(graph, twin, colors, probe=probe, adaptive=adaptive)
             for patch in reversed(removed)]
    assert twin == graph.twin
    assert all(colors[d] == colors[e] for d, e in enumerate(twin))
    assert all(sorted(colors[d] for d in incident) == list(birkhoff.COLORS) for incident in graph.darts)
    result = {'kempe_rounds': sum(rounds for rounds, _ in kempe),
              'max_rounds': max((rounds for rounds, _ in kempe), default=0),
              'kempe_dart_visits': sum(visits for _, visits in kempe)}
    if include_colors:
        result['colors'] = colors
    return result


def theta_colors(live):
    edges = [(d, e) for d, e in enumerate(live.twin) if e > d]
    assert len(edges) == 3
    return {slot: c for c, edge in zip(birkhoff.COLORS, edges) for slot in edge}


def diamond_reduction(graph, hexagons=False, start_index=1, *,
                      probe=False, adaptive=False, prefer_low_rank=False, include_colors=False):
    """Repeat whole-face cleanup and replacement of a certified configuration."""
    live = LiveFaces(graph)
    removed = live.clean_small_faces()
    core_faces = [len(live.faces)]
    failed_caps = 0
    while len(live.faces) > 3:
        selected = None
        first_core = len(core_faces) == 1
        for i, (_, patch) in enumerate(live.diamonds(hexagons), 1):
            if first_core and i < start_index:
                continue
            selected = live.cap(patch, prefer_low_rank=prefer_low_rank)
            if selected is not None:
                break
            failed_caps += 1
        if selected is None:
            break
        removed.append(patch)
        live = selected
        removed.extend(live.clean_small_faces())
        core_faces.append(len(live.faces))
    graph.verify(live.twin, 2 * len(live.faces) - 4)
    result = {'moves': dict(Counter(len(p.edges) for p in removed)), 'core_faces': len(live.faces),
              'first_core_faces': core_faces[0], 'first_diamond_gain': (core_faces[0] - core_faces[1]
                                                                    if len(core_faces) > 1 else None),
              'failed_caps': failed_caps}
    if len(live.faces) == 3:
        result.update(colored=True, **validate_lift(graph, live, removed, theta_colors(live),
                                                   probe=probe, adaptive=adaptive,
                                                   include_colors=include_colors))
    else:
        result['colored'] = False
    return result


def matching_reduction(graph):
    """Use a fresh matching and contract complementary cycles in the primal map."""
    matching = blind_matching(graph)
    anchor = graph.choose_edge(None)
    trials = []
    for seed in range(2):
        factor, _ = improve(Factor(graph, matching[:]), 32, True, True)
        trace = build_trace(factor, factor.owner[graph.origin[anchor]], 0)
        trials.append({'odd_cycles': factor.odd, 'result': trace['result'],
                       'steps': trace['states_through_step']})
        if trace['result'] == 'colored' or seed == 1:
            break
        matching = blind_matching(graph, avoid=matching)
    return {'colored': trials[-1]['result'] == 'colored', 'seeds': trials}


def restart_reduction(graph, try_diamonds):
    """Discard every blocked trace. Each attempt receives the original embedding."""
    trace = ordinary_prefix(graph, 'smallest')
    trace.pop('colors', None)
    attempts = [{'method': 'smallest_edge', **trace}]
    if trace['result'] == 'colored':
        return {'colored_by': 'smallest_edge', 'attempts': attempts}
    if try_diamonds:
        trace = diamond_reduction(graph)
        attempts.append({'method': 'diamonds', **trace})
        if trace['colored']:
            return {'colored_by': 'diamonds', 'attempts': attempts}
    trace = diamond_reduction(graph, hexagons=True)
    attempts.append({'method': 'patches', **trace})
    if trace['colored']:
        return {'colored_by': 'patches', 'attempts': attempts}
    trace = matching_reduction(graph)
    attempts.append({'method': 'matching', **trace})
    return {'colored_by': 'matching' if trace['colored'] else None, 'attempts': attempts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--first', type=int, default=1)
    parser.add_argument('--last', type=int)
    parser.add_argument('--mode', choices=('starts', 'diamonds', 'patches', 'restart'), default='starts')
    parser.add_argument('--start-index', type=int, default=1)
    parser.add_argument('--try-diamonds', action='store_true',
                        help='Also try the whole-diamond rule before the mixed rule in restart mode')
    parser.add_argument('--probe-kempe', action='store_true',
                        help='Probe the exterior paths in parallel in the diamonds or patches mode')
    parser.add_argument('--adaptive-kempe', action='store_true',
                        help='Probe all certified color pairs in the diamonds or patches mode')
    parser.add_argument('--prefer-low-rank-caps', action='store_true',
                        help='Try the caps in boundary rank order in the diamonds or patches mode')
    args = parser.parse_args()
    if args.first < 1 or args.last is not None and args.last < args.first or args.start_index < 1:
        parser.error('Invalid line range or starting patch index')
    prefixes = {}
    status = Counter()
    with args.input.open() as stream:
        for number, line in enumerate(stream, 1):
            if args.last is not None and number > args.last:
                break
            if number < args.first:
                continue
            raw = json.loads(line)
            graph = PlaneMap([[edge[:2] for edge in face] for face in raw])
            if args.mode == 'starts':
                oracle = original_colors(graph, raw) if len(raw[0][0]) == 3 else None
                result = trace_comparison(graph, oracle)
                for key, row in result['starts'].items():
                    prefixes.setdefault(key, []).append(row['steps'])
                    status[key, row['result']] += 1
            elif args.mode == 'restart':
                result = restart_reduction(graph, args.try_diamonds)
                status[args.mode, result['colored_by'] or 'blocked'] += 1
            else:
                result = diamond_reduction(graph, args.mode == 'patches', args.start_index,
                                           probe=args.probe_kempe,
                                           adaptive=args.adaptive_kempe,
                                           prefer_low_rank=args.prefer_low_rank_caps)
                status[args.mode, str(result['colored'])] += 1
            print(json.dumps({'map': number, **result}), flush=True)
    print(json.dumps({'status': [[*key, count] for key, count in sorted(status.items())],
                      'steps': {k: [min(s), median(s), max(s)] for k, s in prefixes.items()}}))


if __name__ == '__main__':
    main()
