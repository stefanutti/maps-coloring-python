"""Seed the cycle-guided reduction from an uncolored simple cubic map."""

import argparse
from collections import Counter
import json
from pathlib import Path
import time

import networkx as nx

from oracle_cycle_wave import COLOR, Embedding, Reduction


class PartialColoring:
    def __init__(self, faces):
        directed = [(u, v) for face in faces for u, v in face]
        if len(set(directed)) != len(directed):
            raise ValueError('This experiment requires a simple cubic embedding')
        self.edges = sorted({tuple(sorted(e)) for e in directed})
        if 2*len(self.edges) != len(directed):
            raise ValueError('Every edge must have two opposite darts')
        self.edge_id = {edge: i for i, edge in enumerate(self.edges)}
        self.incident = {}
        for i, (u, v) in enumerate(self.edges):
            self.incident.setdefault(u, []).append(i)
            self.incident.setdefault(v, []).append(i)
        if any(len(row) != 3 for row in self.incident.values()):
            raise ValueError('Every vertex must have degree three')
        self.mask = dict.fromkeys(self.incident, 0)
        self.color = [-1] * len(self.edges)
        self.open = set(range(len(self.edges)))
        self.frozen = set()
        self.counts = Counter()

    def put(self, edge, color):
        u, v = self.edges[edge]
        old = self.color[edge]
        if old >= 0:
            self.mask[u] ^= 1 << old
            self.mask[v] ^= 1 << old
        if color >= 0:
            assert (self.mask[u] | self.mask[v]) & (1 << color) == 0
            self.mask[u] |= 1 << color
            self.mask[v] |= 1 << color
            self.open.discard(edge)
        else:
            self.open.add(edge)
        self.color[edge] = color

    def matching(self, *, reverse=False):
        graph = nx.Graph()
        graph.add_edges_from(reversed(self.edges) if reverse else self.edges)
        matching = nx.max_weight_matching(graph, maxcardinality=True)
        if len(matching)*2 != len(self.incident):
            raise ValueError('No perfect matching')
        return matching

    def factor_cycles(self, matching_edges):
        remaining = set(range(len(self.edges))) - matching_edges
        for start in range(len(self.edges)):
            if start not in remaining:
                continue
            cycle = []
            e, v = start, self.edges[start][0]
            while e in remaining:
                remaining.remove(e)
                cycle.append((v, e))
                u, w = self.edges[e]
                v = w if v == u else u
                e = next(f for f in self.incident[v] if f != e and f not in matching_edges)
            assert e == start
            yield cycle

    def seed_by_matching(self, matching):
        blue = {self.edge_id[tuple(sorted(e))] for e in matching}
        assert len(blue)*2 == len(self.incident)
        for e in sorted(blue):
            self.put(e, 2)
        for cycle in self.factor_cycles(blue):
            self.counts['factor_cycles'] += 1
            odd = len(cycle) % 2
            if odd:
                self.counts['odd_cycles'] += 1
            for i, (_, e) in enumerate(cycle[odd:]):
                self.put(e, i % 2)
        assert len(self.open) == self.counts['odd_cycles']

    def missing(self, vertex):
        return [c for c in range(3) if not self.mask[vertex] & (1 << c)]

    def path(self, start, a, b):
        assert a in self.missing(start)
        at, trail = start, []
        while True:
            edges = self.incident[at]
            e = next((e for e in edges if self.color[e] == b), None)
            if e is None:
                return trail, at
            trail.append(e)
            u, v = self.edges[e]
            at = v if u == at else u
            a, b = b, a

    def swap(self, path, a, b):
        bits = (1 << a) | (1 << b)
        for e in path:
            assert self.color[e] in (a, b)
            self.color[e] ^= a ^ b
            u, v = self.edges[e]
            self.mask[u] ^= bits
            self.mask[v] ^= bits

    def close(self, edge):
        u, v = self.edges[edge]
        common = 7 ^ (self.mask[u] | self.mask[v])
        if common:
            self.put(edge, (common & -common).bit_length() - 1)
            self.counts['closed_by_shared_color'] += 1
            return True
        for a in self.missing(u):
            for b in self.missing(v):
                path, end = self.path(u, a, b)
                if end != v and self.frozen.isdisjoint(path):
                    self.swap(path, a, b)
                    self.put(edge, b)
                    self.counts['closed_by_chain'] += 1
                    return True
        return False

    def third_pair_moves(self, edge):
        ends = self.edges[edge]
        for u, v in (ends, ends[::-1]):
            for a in self.missing(u):
                for c in range(3):
                    if self.mask[u] & self.mask[v] & (1 << c):
                        path, end = self.path(u, a, c)
                        if self.frozen.isdisjoint(path):
                            yield (u, end), path, a, c

    def try_third_pair(self, edge):
        for endpoints, path, a, c in self.third_pair_moves(edge):
            self.counts['third_pair_probes'] += 1
            self.swap(path, a, c)
            affected = {e for vertex in endpoints for e in self.incident[vertex]} & self.open
            for target in [edge] + sorted(affected - {edge}):
                if self.close(target):
                    self.counts['closed_after_third_pair'] += 1
                    return True
            self.swap(path, a, c)
        return False

    def circulate(self, edge, ring_path):
        shifted = []
        target = edge
        for following in [*ring_path, None]:
            if self.try_third_pair(target):
                self.counts['kept_shifts'] += len(shifted)
                return True
            if following in self.frozen:
                break
            if following is not None:
                color = self.color[following]
                self.put(following, -1)
                self.put(target, color)
                shifted.append((target, following, color))
                target = following
                self.counts['tried_shifts'] += 1
        for previous, following, color in reversed(shifted):
            self.put(previous, -1)
            self.put(following, color)
        return False

    def try_locked_cycle(self, edge):
        u, v = self.edges[edge]
        a = self.missing(u)[0]
        b = self.missing(v)[0]
        trail, end = self.path(u, a, b)
        if end != v:
            return self.try_third_pair(edge)
        assert len(trail) % 2 == 0
        if self.circulate(edge, trail):
            return True
        if not self.frozen.isdisjoint(trail):
            return False
        self.swap(trail, a, b)
        if self.circulate(edge, trail):
            return True
        self.swap(trail, a, b)
        return False

    def repair_one(self):
        ordered = sorted(self.open)
        return any(self.close(edge) for edge in ordered) or any(self.try_locked_cycle(edge) for edge in ordered)

    def prepare_repair(self):
        for edge in sorted(self.open):
            for _, path, a, c in self.third_pair_moves(edge):
                self.counts['extra_switch_probes'] += 1
                self.swap(path, a, c)
                if self.repair_one():
                    self.counts['closed_with_extra_switch'] += 1
                    return True
                self.swap(path, a, c)
        return False

    def solve(self):
        while self.open:
            before = len(self.open)
            if self.repair_one() or self.prepare_repair():
                assert len(self.open) == before - 1
            else:
                break
        return not self.open

    def colored_embedding(self, faces):
        assert not self.open and all(mask == 7 for mask in self.mask.values())
        names = tuple(COLOR)
        return [[(u, v, names[self.color[self.edge_id[min(u, v), max(u, v)]]]) for u, v in face]
                for face in faces]


def boundary_edges(vertices):
    return list(zip(vertices, vertices[1:] + vertices[:1]))


class BlindWave:
    def __init__(self, faces, graph, matching):
        self.original_faces = faces
        matching = {tuple(sorted(e)) for e in matching}
        matching_ids = {graph.edge_id[e] for e in matching}
        cycles = [[u for u, _ in cycle] for cycle in graph.factor_cycles(matching_ids)]
        owner = {u: i for i, cycle in enumerate(cycles) for u in cycle}
        face_of = {(u, v): f for f, face in enumerate(faces) for u, v in face}
        adjacency = [[] for _ in faces]
        for u, v in sorted(matching):
            a, b = face_of[u, v], face_of[v, u]
            adjacency[a].append(b)
            adjacency[b].append(a)
        candidates = []
        seen = set()
        for f in range(len(faces)):
            if f in seen:
                continue
            region = [f]
            seen.add(f)
            boundary = set()
            for g in region:
                boundary.update(owner[u] for u, v in faces[g] if (min(u, v), max(u, v)) not in matching)
                for h in adjacency[g]:
                    if h not in seen:
                        seen.add(h)
                        region.append(h)
            if len(region) > 1 and len(boundary) == 1:
                ring = cycles[next(iter(boundary))]
                final_length = len(ring) - 2*(len(region) - 1)
                if len(ring) % 2 == 0 and final_length >= 4:
                    candidates.append((len(region), final_length, -f, ring, set(region)))
        for _, _, _, ring, region in sorted(candidates, reverse=True):
            if face_of[ring[0], ring[1]] not in region:
                ring = ring[::-1]
            assert all(face_of[u, v] in region for u, v in boundary_edges(ring))
            chords = {(u, v) for u, v in matching if face_of[u, v] in region}
            marked = {v for chord in chords for v in chord}
            assert marked <= set(ring) and len(chords) == len(region) - 1
            reduced_ring = [u for u in ring if u not in marked]
            reduced_faces = [boundary_edges(reduced_ring)]
            reduced_faces.extend(boundary_edges([u for u, _ in face if u not in marked])
                                 for f, face in enumerate(faces) if f not in region)
            if any(len(face) < 3 for face in reduced_faces):
                continue
            try:
                smaller = PartialColoring(reduced_faces)
            except ValueError:
                continue
            self.ring, self.reduced_ring = ring, reduced_ring
            self.marked, self.chords = marked, chords
            self.reduced_faces = reduced_faces
            self.solver = smaller
            self.solver.seed_by_matching(matching - chords)
            self.solver.frozen.update(e for u in reduced_ring for e in smaller.incident[u])
            return
        raise ValueError('No eligible single-cycle disk with a simple reduced embedding')

    def lift(self):
        reduced = self.solver.colored_embedding(self.reduced_faces)
        colors = {(min(u, v), max(u, v)): c for face in reduced for u, v, c in face}
        expanded = {}
        ring = self.ring
        start = ring.index(self.reduced_ring[0])
        ring = ring[start:] + ring[:start]
        arcs = boundary_edges(ring)
        surviving = [i for i, u in enumerate(ring) if u not in self.marked]
        for a, b in zip(surviving, surviving[1:] + [len(ring)]):
            u, v = ring[a], ring[b % len(ring)]
            color = colors[min(u, v), max(u, v)]
            assert color in ('red', 'green')
            for x, y in arcs[a:b]:
                expanded[min(x, y), max(x, y)] = color
        marks = [i for i, u in enumerate(ring) if u in self.marked]
        for a, b in zip(marks[::2], marks[1::2]):
            for u, v in arcs[a:b]:
                key = (min(u, v), max(u, v))
                expanded[key] = 'red' if expanded[key] == 'green' else 'green'
        colors.update(expanded)
        colors.update(dict.fromkeys(self.chords, 'blue'))
        return [[(u, v, colors[min(u, v), max(u, v)]) for u, v in face]
                for face in self.original_faces]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--line', type=int, default=1)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--reverse-matching-order', action='store_true')
    parser.add_argument('--wave-first', action='store_true',
                        help='Reduce an even cycle disk before repairing the odd cycles')
    options = parser.parse_args()
    with options.input.open() as stream:
        line = next((line for i, line in enumerate(stream, 1) if i == options.line), None)
    if line is None:
        parser.error('No such input line')
    faces = json.loads(line)
    solver = PartialColoring(faces)
    start = time.perf_counter()
    matching = solver.matching(reverse=options.reverse_matching_order)
    matched = time.perf_counter()
    wave = None
    if options.wave_first:
        try:
            wave = BlindWave(faces, solver, matching)
        except ValueError as exc:
            print(json.dumps({'map': options.line, 'colored': False, 'reason': str(exc)}), flush=True)
            return
        solver = wave.solver
    else:
        solver.seed_by_matching(matching)
    solved = solver.solve()
    finished = time.perf_counter()
    result = {'map': options.line, 'faces': len(faces), 'colored': solved,
              'remaining': len(solver.open), **solver.counts,
              'matching_seconds': round(matched - start, 3), 'repair_seconds': round(finished - matched, 3)}
    if wave is not None:
        result.update(precoloring_merges=len(wave.chords), faces_to_color=len(wave.reduced_faces),
                      protected_cycle_before=len(wave.ring), protected_cycle_after=len(wave.reduced_ring))
    print(json.dumps(result), flush=True)
    if solved:
        colored = wave.lift() if wave is not None else solver.colored_embedding(faces)
        reduction = Reduction(Embedding(colored))
        print(json.dumps(reduction.run()), flush=True)
        if options.output is not None:
            with options.output.open('x') as out:
                out.write(json.dumps(colored) + '\n')


if __name__ == '__main__':
    main()
