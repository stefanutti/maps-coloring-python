"""Reduce a plane cubic map to Theta while retaining a chosen edge as a path segment."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
from statistics import median


class PlaneMap:
    """Keep the original directed edge slots and the rotations of the primal map."""

    def __init__(self, faces):
        labels = list(dict.fromkeys(u for boundary in faces for u, _ in boundary))
        vertex = {label: index for index, label in enumerate(labels)}
        self.labels = labels
        self.origin = []
        self.face = []
        self.boundaries = []
        self.darts = [[] for _ in labels]
        directed = defaultdict(list)
        for face, boundary in enumerate(faces):
            assert len(boundary) >= 2
            assert all(v == following[0] for (_, v), following in
                       zip(boundary, boundary[1:] + boundary[:1]))
            ring = []
            for u, v in boundary:
                u, v = vertex[u], vertex[v]
                assert u != v
                dart = len(self.origin)
                self.origin.append(u)
                self.face.append(face)
                self.darts[u].append(dart)
                directed[u, v].append(dart)
                ring.append(dart)
            self.boundaries.append(ring)
        assert all(len(incident) == 3 for incident in self.darts)

        self.twin = [-1] * len(self.origin)
        for (u, v), forward in directed.items():
            if u > v:
                continue
            backward = directed[v, u]
            assert len(forward) == len(backward)
            if len(forward) == 2:
                # The two parallels bound one digon. Pair each occurrence on
                # the digon with an occurrence on a face outside the digon.
                if any(self.face[a] == self.face[b] for a, b in zip(forward, backward)):
                    backward = backward[::-1]
            if len(forward) == 3:
                assert len(labels) == 2
                backward = [next(b for b in backward if self.face[b] == self.face[a])
                            for a in forward]
                backward = backward[1:] + backward[:1]
            for a, b in zip(forward, backward):
                assert self.face[a] != self.face[b]
                self.twin[a], self.twin[b] = b, a

        self.rotation = [-1] * len(self.twin)
        for ring in self.boundaries:
            for a, b in zip(ring, ring[1:] + ring[:1]):
                assert self.twin[a] >= 0
                self.rotation[self.twin[a]] = b
        for a, b, c in self.darts:
            assert self.rotation[a] in (b, c)
            assert self.rotation[self.rotation[self.rotation[a]]] == a
        self.verify(self.twin, len(labels))

    def choose_edge(self, endpoints):
        if endpoints is None:
            return min(range(len(self.twin)), key=lambda d: (
                self.labels[self.origin[d]], self.labels[self.origin[self.twin[d]]], d))
        u, v = endpoints
        for d, opposite in enumerate(self.twin):
            if (self.labels[self.origin[d]], self.labels[self.origin[opposite]]) == (u, v):
                return d
        raise ValueError(f'No edge with endpoints {u}, {v}')

    def facial_cycles(self, anchor):
        cycles = []
        for d in (anchor, self.twin[anchor]):
            ring = self.boundaries[self.face[d]]
            index = ring.index(d)
            ring = ring[index:] + ring[:index]
            if d != anchor:
                ring = [self.twin[edge] for edge in ring[:1] + ring[:0:-1]]
            cycles.append(ring)
        return cycles

    def kempe_cycle(self, colors, anchor, excluded):
        cycle = [anchor]
        opposite = self.twin[anchor]
        while True:
            dart = next(d for d in self.darts[self.origin[opposite]]
                        if d != opposite and colors[d] != excluded)
            if dart == anchor:
                break
            cycle.append(dart)
            opposite = self.twin[dart]
        assert len(cycle) % 2 == 0
        return cycle

    def verify(self, twin, vertex_count):
        live = set()
        for incident in self.darts:
            if twin[incident[0]] >= 0:
                live.update(incident)
            else:
                assert all(twin[d] == -1 for d in incident)
        assert len(live) == 3 * vertex_count
        for d in live:
            e = twin[d]
            assert e in live and twin[e] == d and self.origin[d] != self.origin[e]
        start = self.origin[next(iter(live))]
        reached = {start}
        queue = [start]
        for u in queue:
            for d in self.darts[u]:
                v = self.origin[twin[d]]
                if v not in reached:
                    reached.add(v)
                    queue.append(v)
        assert len(reached) == vertex_count

        faces = 0
        for start in range(len(twin)):
            if start not in live:
                continue
            d = start
            seen = set()
            while d in live:
                assert twin[d] not in seen
                live.remove(d)
                seen.add(d)
                d = self.rotation[twin[d]]
            assert d == start and len(seen) == len({self.origin[e] for e in seen})
            faces += 1
        assert faces == vertex_count // 2 + 2


def theta_seed(graph, cycles):
    """Retain one cycle and one open ear from the other cycle, both rooted at the anchor."""
    first, second = sorted(cycles, key=lambda cycle: (len(cycle), cycle))
    vertices = {graph.origin[d] for d in first}
    keep = bytearray(len(graph.twin))
    for d in first:
        keep[d] = keep[graph.twin[d]] = 1
    overlap = sum(keep[d] for d in second)
    start = next(index for index, d in enumerate(second) if not keep[d])
    branches = [graph.origin[second[start]]]
    for d in second[start:]:
        arrival = graph.twin[d]
        keep[d] = keep[arrival] = 1
        if graph.origin[arrival] in vertices:
            branches.append(graph.origin[arrival])
            break
    assert len(set(branches)) == 2 and branches[0] in vertices
    return keep, branches, {'cycles': [len(first), len(second)], 'shared_edges': overlap}


def open_ears(graph, keep):
    """Extend the seed using DFS chains rooted at the vertices of the seed."""
    origin, twin, darts = graph.origin, graph.twin, graph.darts
    degree = [sum(keep[d] for d in incident) for incident in darts]
    order = [v for v, count in enumerate(degree) if count]
    discovery = [-1] * len(darts)
    parent = [-1] * len(darts)
    for v in order:
        discovery[v] = 0
    stack = [d for v in reversed(order) for d in reversed(darts[v]) if not keep[d]]
    while stack:
        d = stack.pop()
        v = origin[twin[d]]
        if discovery[v] == -1:
            discovery[v] = len(order)
            parent[v] = twin[d]
            order.append(v)
            stack.extend(reversed(darts[v]))
    assert len(order) == len(darts), 'The primal graph must be connected'

    ears = []
    for u in order:
        for d in darts[u]:
            arrival = twin[d]
            v = origin[arrival]
            if keep[d] or d == parent[u] or arrival == parent[v]:
                continue
            if (discovery[u], d) >= (discovery[v], arrival):
                continue
            while degree[v] == 0:
                degree[v] = 2
                assert parent[v] >= 0
                arrival = twin[parent[v]]
                v = origin[arrival]
            assert u != v and degree[u] == degree[v] == 2
            degree[u] = degree[v] = 3
            ears.append((d, arrival))
    assert all(count == 3 for count in degree), 'The primal graph must be bridgeless'
    assert 2 * len(ears) == len(degree) - 2
    return ears


def remove_edge(graph, twin, d):
    """Delete an edge and suppress its endpoints in the primal embedding."""
    e = twin[d]
    twin[d] = twin[e] = -1
    joins = []
    for deleted in (d, e):
        u = graph.origin[deleted]
        a, b = [slot for slot in graph.darts[u] if slot != deleted]
        left, right = twin[a], twin[b]
        assert left >= 0 and right >= 0
        assert graph.origin[left] != graph.origin[right]
        twin[left], twin[right] = right, left
        twin[a] = twin[b] = -1
        joins.append((left, a, right, b))
    return d, e, joins


def verify_replay(graph, twin, history):
    for d, e, joins in reversed(history):
        for left, a, right, b in reversed(joins):
            assert twin[left] == right and twin[a] == twin[b] == -1
            twin[left], twin[a], twin[right], twin[b] = a, left, b, right
        assert twin[d] == twin[e] == -1
        twin[d], twin[e] = e, d
    assert twin == graph.twin


def run_reduction(graph, anchor, cycles, check_every, on_step=None):
    keep, branches, stats = theta_seed(graph, cycles)
    stats['seed_vertices'] = sum(any(keep[d] for d in incident) for incident in graph.darts)
    ears = open_ears(graph, keep)
    twin = graph.twin[:]
    history = []
    vertices = len(graph.labels)
    for step, (d, e) in enumerate(reversed(ears), 1):
        assert twin[d] == e and not keep[d]
        record = remove_edge(graph, twin, d)
        for left, a, right, b in record[2]:
            assert keep[a] == keep[b]
            keep[left] = keep[right] = keep[a]
            if anchor in (a, b):
                anchor = left
        history.append(record)
        if on_step is not None:
            on_step(*record)
        vertices -= 2
        if check_every and step % check_every == 0:
            graph.verify(twin, vertices)

    assert vertices == 2 and twin[anchor] >= 0 and keep[anchor]
    assert {graph.origin[anchor], graph.origin[twin[anchor]]} == set(branches)
    assert all(keep[d] for d, e in enumerate(twin) if e >= 0)
    graph.verify(twin, 2)
    stats['theta_vertices'] = sorted(graph.labels[v] for v in branches)
    stats['steps'] = len(history)
    verify_replay(graph, twin, history)
    return stats


def original_colors(graph, raw):
    colors = [record[2] for face in raw for record in face]
    palette = sorted(set(colors))
    assert len(palette) == 3
    assert all(sorted(colors[d] for d in incident) == palette for incident in graph.darts)
    if len(graph.labels) == 2:
        # Either cyclic pairing encodes the same abstract Theta.
        for d in graph.darts[0]:
            colors[graph.twin[d]] = colors[d]
    assert all(colors[d] == colors[e] for d, e in enumerate(graph.twin))
    return colors, palette


def oracle_profile(graph, colors, palette):
    owners = {}
    for excluded in palette:
        owner = [-1] * len(graph.labels)
        for v, incident in enumerate(graph.darts):
            if owner[v] == -1:
                start = next(d for d in incident if colors[d] != excluded)
                for d in graph.kempe_cycle(colors, start, excluded):
                    owner[graph.origin[d]] = v
        owners[excluded] = owner

    groups = Counter()
    chord_groups = Counter()
    other_colors = {c: [other for other in palette if c != other] for c in palette}
    for d, e in enumerate(graph.twin):
        if d < e:
            color = colors[d]
            u, v = graph.origin[d], graph.origin[e]
            first, second = other_colors[color]
            group = (color, owners[first][u], owners[second][u])
            groups[group] += 1
            if owners[color][u] == owners[color][v]:
                chord_groups[group] += 1
    return {
        'edges': sum(groups.values()),
        'single_intersection': sum(count == 1 for count in groups.values()),
        'chords': sum(chord_groups.values()),
        'single_intersection_and_chord': sum(chord_groups[key] for key, count in groups.items()
                                             if count == 1),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--first', type=int, default=1)
    parser.add_argument('--last', type=int)
    parser.add_argument('--edge', type=int, nargs=2, metavar=('U', 'V'))
    parser.add_argument('--oracle', action='store_true', help='Also use and measure the Kempe cycles')
    parser.add_argument('--check-every', type=int, default=0,
                        help='Verify every N intermediate maps as well as both endpoints')
    args = parser.parse_args()
    if args.first < 1 or (args.last is not None and args.last < args.first) or args.check_every < 0:
        parser.error('Invalid line range or check frequency')

    completed = 0
    steps = 0
    overlap = []
    seed_sizes = {'blind': [], 'oracle': []}
    profile = Counter()
    with args.input.open() as stream:
        for line, raw in enumerate(stream, 1):
            if args.last is not None and line > args.last:
                break
            if line < args.first:
                continue
            raw = json.loads(raw)
            graph = PlaneMap([[edge[:2] for edge in face] for face in raw])
            anchor = graph.choose_edge(args.edge)
            blind = run_reduction(graph, anchor, graph.facial_cycles(anchor), args.check_every)
            result = {'map': line, 'edge': [graph.labels[graph.origin[d]]
                                           for d in (anchor, graph.twin[anchor])],
                      'faces': len(graph.boundaries), 'blind': blind}
            steps += blind['steps']
            seed_sizes['blind'].append(blind['seed_vertices'])
            if args.oracle:
                colors, palette = original_colors(graph, raw)
                cycles = [graph.kempe_cycle(colors, anchor, excluded) for excluded in palette
                          if colors[anchor] != excluded]
                oracle = run_reduction(graph, anchor, cycles, args.check_every)
                result['oracle'] = oracle
                assert oracle['steps'] == blind['steps']
                seed_sizes['oracle'].append(oracle['seed_vertices'])
                overlap.append(oracle['shared_edges'])
                result['oracle_edges'] = oracle_profile(graph, colors, palette)
                profile.update(result['oracle_edges'])
            completed += 1
            print(json.dumps(result), flush=True)
    if not completed:
        parser.error('No maps in the selected range')
    totals = {'maps': completed, 'steps_per_mode': steps,
              'seed_vertices_min_median_max': {mode: [min(sizes), median(sizes), max(sizes)]
                                               for mode, sizes in seed_sizes.items() if sizes}}
    if args.oracle:
        totals['same_anchor_shared_edges_min_median_max'] = [min(overlap), median(overlap), max(overlap)]
        totals['same_anchor_single_intersection'] = overlap.count(1)
        totals['oracle_edges'] = dict(profile)
    print(json.dumps({'totals': totals}))


if __name__ == '__main__':
    main()
