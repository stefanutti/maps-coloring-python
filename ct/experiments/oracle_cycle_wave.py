"""Reduce a colored plane cubic map while tracking a fixed bichromatic factor."""

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
import heapq
import json
from pathlib import Path


COLOR = {"red": 0, "green": 1, "blue": 2}


@dataclass
class Step:
    swaps: list[tuple[int, int]]
    joins: list[tuple[int, int, int, int]]
    vertices: list[int]
    deleted_matching_edges: list[tuple[int, int]]
    digon_first_color: int = -1


class Embedding:
    """Immutable dart slots, with their original vertex and face labels."""

    def __init__(self, faces):
        self.labels = sorted({u for face in faces for u, _, _ in face})
        vertex_id = {label: i for i, label in enumerate(self.labels)}
        self.origin = []
        self.color = []
        self.face = []
        self.darts = [[] for _ in self.labels]
        self.boundaries = []
        keyed = {}
        ends = []
        for f, boundary in enumerate(faces):
            ring = []
            for u, v, color in boundary:
                u, v, c = vertex_id[u], vertex_id[v], COLOR[color]
                assert u != v and (u, v, c) not in keyed
                d = len(self.origin)
                keyed[u, v, c] = d
                ends.append(v)
                self.origin.append(u)
                self.color.append(c)
                self.face.append(f)
                self.darts[u].append(d)
                ring.append(d)
            assert len(ring) >= 2
            self.boundaries.append(ring)
        self.twin = [keyed[v, u, c] for u, v, c in zip(self.origin, ends, self.color)]
        self.rotation = [-1] * len(self.origin)
        for ring in self.boundaries:
            for d, e in zip(ring, ring[1:] + ring[:1]):
                assert ends[d] == self.origin[e]
                self.rotation[self.twin[d]] = e
        for v, incident in enumerate(self.darts):
            assert sorted(self.color[d] for d in incident) == [0, 1, 2]
            a, b, c = incident
            assert {self.rotation[a], self.rotation[b], self.rotation[c]} == {a, b, c}
            assert all(self.rotation[d] != d and self.origin[d] == v for d in incident)

    def factor(self, third_color):
        third = [next(d for d in incident if self.color[d] == third_color) for incident in self.darts]
        owner = [-1] * len(self.labels)
        forward = [-1] * len(self.labels)
        backward = [-1] * len(self.labels)
        cycles = []
        for start in range(len(owner)):
            if owner[start] != -1:
                continue
            cycle = []
            at = start
            onward = min(d for d in self.darts[at] if d != third[at])
            while owner[at] == -1:
                owner[at] = len(cycles)
                cycle.append(at)
                forward[at] = onward
                backward[at] = next(d for d in self.darts[at] if d not in (onward, third[at]))
                arriving = self.twin[onward]
                at = self.origin[arriving]
                onward = next(d for d in self.darts[at] if d not in (arriving, third[at]))
            assert at == start and len(cycle) >= 2 and len(cycle) % 2 == 0
            cycles.append(cycle)
        return cycles, owner, forward, backward, third

    def choose_wave(self):
        best, choice = (-1,), None
        for column, third_color in enumerate(COLOR.values()):
            factor = self.factor(third_color)
            cycles, owner, _, _, _ = factor
            regions = [[] for _ in self.boundaries]
            for d, e in enumerate(self.twin):
                if d < e and self.color[d] == third_color:
                    a, b = self.face[d], self.face[e]
                    regions[a].append(b)
                    regions[b].append(a)
            seen = set()
            for f in range(len(regions)):
                if f in seen:
                    continue
                queue = [f]
                seen.add(f)
                boundary = set()
                for g in queue:
                    boundary.update(owner[self.origin[d]] for d in self.boundaries[g]
                                    if self.color[d] != third_color)
                    for h in regions[g]:
                        if h not in seen:
                            seen.add(h)
                            queue.append(h)
                if len(boundary) != 1:
                    continue
                guide = next(iter(boundary))
                chords = len(queue) - 1
                length = len(cycles[guide])
                if length - 2*chords < 2:
                    continue
                score = (chords, length, -column, -f)
                if score > best:
                    best = score
                    choice = third_color, factor, guide, set(queue)
        if choice is None:
            factor = self.factor(2)
            guide = max(range(len(factor[0])), key=lambda i: len(factor[0][i]))
            choice = 2, factor, guide, set()
        return choice


class Reduction:
    """Update twin pairs and face unions as original vertices disappear."""

    def __init__(self, graph, trace=False):
        self.graph = graph
        self.third_color, factor, self.guide, self.region = graph.choose_wave()
        self.cycles, self.owner, self.forward, self.backward, self.third = factor
        self.twin = graph.twin[:]
        self.color = graph.color[:]
        self.live = [True] * len(graph.labels)
        self.length = list(map(len, self.cycles))
        self.vertices = len(self.live)
        self.parent = list(range(len(graph.boundaries)))
        self.boundary = list(map(set, graph.boundaries))
        self.thirds = [{d for d in face if self.third[graph.origin[d]] == d}
                       for face in graph.boundaries]
        self.on_guide = [sum(self.on_guiding_cycle(d) for d in face) for face in graph.boundaries]
        self.small_faces = {f for f, sides in enumerate(self.thirds) if len(sides) in (2, 3)}
        self.digons = [i for i, length in enumerate(self.length) if length == 2 and i != self.guide]
        heapq.heapify(self.digons)
        self.loops = []
        for d in self.third:
            if d < self.twin[d]:
                self.queue_loop(d)
        self.stats = Counter()
        self.stats['initial_cycles'] = len(self.cycles)
        self.stats['initial_guide_length'] = self.length[self.guide]
        self.history = []
        self.trace = [] if trace else None

    def find(self, f):
        while f != self.parent[f]:
            self.parent[f] = self.parent[self.parent[f]]
            f = self.parent[f]
        return f

    def on_guiding_cycle(self, d):
        v = self.graph.origin[d]
        return self.owner[v] == self.guide and d != self.third[v]

    def refresh(self, f):
        if len(self.thirds[f]) in (2, 3):
            self.small_faces.add(f)
        else:
            self.small_faces.discard(f)

    def merge(self, d):
        a = self.find(self.graph.face[d])
        b = self.find(self.graph.face[self.twin[d]])
        assert a != b
        if len(self.boundary[a]) < len(self.boundary[b]):
            a, b = b, a
        self.parent[b] = a
        self.boundary[a].update(self.boundary[b])
        self.boundary[b].clear()
        self.thirds[a].update(self.thirds[b])
        self.thirds[b].clear()
        self.on_guide[a] += self.on_guide[b]
        self.on_guide[b] = 0
        self.small_faces.discard(b)
        self.refresh(a)
        return a

    def queue_loop(self, d):
        e = self.twin[d]
        u, v = self.graph.origin[d], self.graph.origin[e]
        if self.owner[u] == self.owner[v]:
            heapq.heappush(self.loops, (self.owner[u] != self.guide, min(d, e), max(d, e)))

    def next_loop(self):
        while self.loops:
            _, d, e = heapq.heappop(self.loops)
            if self.live[self.graph.origin[d]] and self.live[self.graph.origin[e]] and self.twin[d] == e:
                return d
        return None

    def rewire(self, a, b, rewired):
        assert a != b and self.graph.origin[a] != self.graph.origin[b]
        rewired.append((a, self.twin[a], b, self.twin[b]))
        self.twin[a], self.twin[b] = b, a

    def remove_vertex(self, u):
        self.live[u] = False
        self.vertices -= 1
        for d in self.graph.darts[u]:
            f = self.find(self.graph.face[d])
            self.boundary[f].remove(d)
            if self.third[u] == d:
                self.thirds[f].remove(d)
                self.refresh(f)
            if self.on_guiding_cycle(d):
                self.on_guide[f] -= 1

    def shortest_arc(self, u, v):
        paths = [[], []]
        at = [u, u]
        while True:
            for i, direction in enumerate((self.forward, self.backward)):
                d = direction[at[i]]
                paths[i].append(d)
                at[i] = self.graph.origin[self.twin[d]]
                if at[i] == v:
                    return paths[i]

    def wave_face(self, f):
        path = []
        start = min(self.boundary[f])
        d = start
        while True:
            path.append(d)
            d = self.graph.rotation[self.twin[d]]
            if d == start:
                break
        assert len(path) == len(self.boundary[f])
        outside = next((i for i, d in enumerate(path) if not self.on_guiding_cycle(d)), None)
        longest = len(path) if outside is None else 0
        consecutive = 0
        if outside is not None:
            for d in path[outside + 1:] + path[:outside]:
                consecutive = consecutive + 1 if self.on_guiding_cycle(d) else 0
                longest = max(longest, consecutive)
        return {'vertices': [self.graph.labels[self.graph.origin[d]] for d in path],
                'colors': [tuple(COLOR)[self.color[d]] for d in path],
                'longest_guide_arc': longest}

    def fuse(self, edges, kind, active_face=None):
        groups = defaultdict(list)
        old_pairs = []
        matching = []
        for d in edges:
            e = self.twin[d]
            u, v = self.graph.origin[d], self.graph.origin[e]
            assert d == self.third[u] and e == self.third[v]
            groups[self.owner[u]].append(u)
            groups[self.owner[v]].append(v)
            old_pairs.append([self.graph.labels[u], self.graph.labels[v]])
            matching.append((d, e))
            self.merge(d)
        flipped, rewired, removed = [], [], []
        for k, endpoints in groups.items():
            assert len(endpoints) == 2 and self.length[k] >= 4
            u, v = sorted(endpoints)
            for d in self.shortest_arc(u, v):
                e = self.twin[d]
                other = 3 - self.third_color - self.color[d]
                flipped.append((d, e))
                self.color[d] = self.color[e] = other
            for x in (u, v):
                a, b = self.forward[x], self.backward[x]
                assert self.color[a] == self.color[b]
                self.rewire(self.twin[a], self.twin[b], rewired)
                self.remove_vertex(x)
                removed.append(x)
            self.length[k] -= 2
            if self.length[k] == 2 and k != self.guide:
                heapq.heappush(self.digons, k)
        self.history.append(Step(flipped, rewired, removed, matching))
        roots = {self.find(self.graph.face[d]) for d in edges}
        if active_face is not None:
            assert roots == {self.find(active_face)}
        self.stats[kind] += 1
        self.stats['merged_faces'] += len(roots)
        self.stats['on_single_cycle'] += sum(not self.thirds[f] for f in roots)
        self.stats['merged_with_guide'] += sum(self.on_guide[f] > 0 for f in roots)
        self.stats['total_perimeter'] += sum(len(self.boundary[f]) for f in roots)
        self.stats['bicolored_perimeter_edges'] += sum(len(self.boundary[f]) - len(self.thirds[f]) for f in roots)
        if self.trace is not None:
            faces = [{'perimeter': len(self.boundary[f]), 'on_guide': self.on_guide[f],
                      'on_factor': len(self.boundary[f]) - len(self.thirds[f])}
                     for f in sorted(roots)]
            if kind == 'wave':
                faces[0].update(self.wave_face(next(iter(roots))))
            self.trace.append({'kind': kind, 'removed_matching_edges': old_pairs,
                               'half_swap_darts': flipped, 'joins': rewired,
                               'guide_length': self.length[self.guide], 'faces': faces})

    def remove_digon(self, k):
        u, v = (u for u in self.cycles[k] if self.live[u])
        a, b = self.twin[self.third[u]], self.twin[self.third[v]]
        first_color = self.color[self.forward[u]]
        rewired = []
        self.rewire(a, b, rewired)
        self.remove_vertex(u)
        self.remove_vertex(v)
        self.history.append(Step([], rewired, [u, v], [], first_color))
        self.length[k] = 0
        self.queue_loop(a)
        self.stats['digon'] += 1
        if self.trace is not None:
            self.trace.append({'kind': 'digon', 'removed_vertices': [self.graph.labels[u], self.graph.labels[v]],
                               'guide_length': self.length[self.guide], 'joins': rewired,
                               'first_cycle_color': tuple(COLOR)[first_color]})

    def initial_wave(self):
        if not self.region:
            return
        first = max(self.region, key=lambda f: (Fraction(self.on_guide[f], len(self.boundary[f])),
                                               self.on_guide[f], -f))
        self.stats['wave_initial_boundary'] = len(self.boundary[first])
        self.stats['wave_initial_on_cycle'] = self.on_guide[first]
        if self.trace is not None:
            self.wave_start = {'original_face': first, **self.wave_face(first)}
        while self.thirds[self.find(first)]:
            f = self.find(first)
            candidates = []
            for d in self.thirds[f]:
                g = self.find(self.graph.face[self.twin[d]])
                length = len(self.boundary[f]) + len(self.boundary[g]) - 4
                overlap = self.on_guide[f] + self.on_guide[g] - 2
                candidates.append((Fraction(overlap, length), overlap, -d, d))
            d = max(candidates)[-1]
            self.fuse([d], 'wave', first)
        f = self.find(first)
        assert len(self.boundary[f]) == self.on_guide[f] == self.length[self.guide]
        self.stats['wave_final_perimeter'] = len(self.boundary[f])

    def from_face(self):
        adjacency = defaultdict(list)
        for u, live in enumerate(self.live):
            if live:
                d = self.third[u]
                e = self.twin[d]
                adjacency[self.owner[u]].append((self.owner[self.graph.origin[e]], min(d, e)))
        ranked = sorted(self.small_faces, key=lambda f: (-self.on_guide[f], len(self.thirds[f]), f))
        for f in ranked:
            edges = sorted(min(d, self.twin[d]) for d in self.thirds[f])
            counts = Counter(self.owner[self.graph.origin[e]] for d in edges for e in (d, self.twin[d]))
            if len(counts) != len(edges) or any(degree != 2 for degree in counts.values()):
                continue
            removed = set(edges)
            seen = {next(iter(adjacency))}
            queue = list(seen)
            for u in queue:
                for v, identity in adjacency[u]:
                    if v not in seen and identity not in removed:
                        seen.add(v)
                        queue.append(v)
            if len(seen) == len(adjacency):
                return f, edges
        raise AssertionError('No removable digon, chord, or two/three-sided face in the quotient')

    def verify_state(self):
        unseen = set()
        for u, active in enumerate(self.live):
            if active:
                assert sorted(self.color[d] for d in self.graph.darts[u]) == [0, 1, 2]
                for d in self.graph.darts[u]:
                    e = self.twin[d]
                    assert self.live[self.graph.origin[e]] and self.graph.origin[e] != u
                    assert self.twin[e] == d and self.color[d] == self.color[e]
                    unseen.add(d)
        assert len(unseen) == 3*self.vertices
        faces = 0
        while unseen:
            seen = set()
            d = next(iter(unseen))
            f = self.find(self.graph.face[d])
            while d in unseen:
                unseen.remove(d)
                seen.add(d)
                d = self.graph.rotation[self.twin[d]]
            assert d in seen and seen == self.boundary[f]
            faces += 1
        assert faces == self.vertices//2 + 2
        start = self.live.index(True)
        reached = {start}
        queue = [start]
        for u in queue:
            for d in self.graph.darts[u]:
                v = self.graph.origin[self.twin[d]]
                if v not in reached:
                    reached.add(v)
                    queue.append(v)
        assert len(reached) == self.vertices

    def verify_replay(self):
        # Begin with the live darts of Theta and recover every inactive slot.
        live = self.live[:]
        twin = [e if live[u] else -1 for u, e in zip(self.graph.origin, self.twin)]
        color = [c if live[u] else -1 for u, c in zip(self.graph.origin, self.color)]
        for step in reversed(self.history):
            for a, ta, b, tb in reversed(step.joins):
                assert twin[a] == b and twin[b] == a and color[a] == color[b] >= 0
                twin[a], twin[ta], twin[b], twin[tb] = ta, a, tb, b
                color[ta] = color[tb] = color[a]
            for d, e in step.swaps:
                assert twin[d] == e and color[d] == color[e]
                assert color[d] not in (-1, self.third_color)
                color[d] = color[e] = 3 - self.third_color - color[d]
            for d, e in step.deleted_matching_edges:
                twin[d], twin[e] = e, d
                color[d] = color[e] = self.third_color
            if step.digon_first_color >= 0:
                u, v = step.vertices
                for d, e, c in ((self.forward[u], self.backward[v], step.digon_first_color),
                                (self.backward[u], self.forward[v],
                                 3 - self.third_color - step.digon_first_color)):
                    twin[d], twin[e] = e, d
                    color[d] = color[e] = c
            for u in step.vertices:
                live[u] = True
                assert sorted(color[d] for d in self.graph.darts[u]) == [0, 1, 2]
        assert all(live) and twin == self.graph.twin and color == self.graph.color

    def run(self):
        self.verify_state()
        self.initial_wave()
        while self.vertices > 2:
            if self.digons:
                self.remove_digon(heapq.heappop(self.digons))
            else:
                d = self.next_loop()
                if d is not None:
                    self.fuse([d], 'chord')
                else:
                    f, edges = self.from_face()
                    self.fuse(edges, f'batch_{len(edges)}', f)
            if len(self.history) % 512 == 0:
                self.verify_state()
        self.verify_state()
        self.verify_replay()
        assert self.length[self.guide] == 2
        assert sum(self.length) == 2
        count = self.stats
        assert (count['wave'] + count['chord'] + count['digon'] + 2*count['batch_2'] + 3*count['batch_3']
                == len(self.graph.boundaries) - 3)
        return {'theta': True, 'exact_replay': True, **self.stats}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--first', type=int, default=1)
    parser.add_argument('--last', type=int)
    parser.add_argument('--trace-first', type=Path)
    options = parser.parse_args()
    if options.first < 1 or (options.last is not None and options.last < options.first):
        parser.error('Invalid range of physical lines')
    totals = Counter()
    with options.input.open() as stream:
        for number, line in enumerate(stream, 1):
            if options.last is not None and number > options.last:
                break
            if number < options.first:
                continue
            graph = Embedding(json.loads(line))
            tracing = options.trace_first is not None and number == options.first
            trial = Reduction(graph, trace=tracing)
            counts = trial.run()
            totals.update(counts)
            totals['maps'] += 1
            print(json.dumps({'map': number, 'faces': len(graph.boundaries),
                              'third_color': tuple(COLOR)[trial.third_color], **counts}), flush=True)
            if tracing:
                with options.trace_first.open('x') as out:
                    json.dump({'map': number, 'third_color': tuple(COLOR)[trial.third_color],
                               'original_guide': [graph.labels[u] for u in trial.cycles[trial.guide]],
                               'initial_wave_face': getattr(trial, 'wave_start', None),
                               'steps': trial.trace}, out, indent=2)
    print(json.dumps({'totals': dict(totals)}))


if __name__ == '__main__':
    main()
