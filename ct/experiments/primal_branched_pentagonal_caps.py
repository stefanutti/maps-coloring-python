"""Recognize and replay a branched tree of pentagonal caps without Kempe swaps."""

import argparse
from collections import deque
from functools import lru_cache
from itertools import product

import networkx as nx

from birkhoff_primal_patch import COLORS
from compare_primal_starts import LiveFaces, theta_colors
from kempe_quadratic_necklace import DODECAHEDRON_FACES
from primal_five_port_tube import cycle_extension
from primal_fullerene_replay import embedded_map, face_edges


def branched_map(depth):
    dodecahedron = nx.Graph(edge for face in DODECAHEDRON_FACES for edge in face_edges(face))
    entrance, left, right = (DODECAHEDRON_FACES[i] for i in (0, 4, 10))
    ports = [next(v for v in dodecahedron[u] if v not in entrance) for u in entrance]
    graph = nx.relabel_nodes(dodecahedron, lambda u: (1, u))
    cap_edges = [(u, v) for u, v in dodecahedron.edges if u not in entrance and v not in entrance]

    def grow(atom, layers):
        if layers:
            for child, face in ((2 * atom, left), (2 * atom + 1, right)):
                removed = {(atom, u) for u in face}
                exterior = [next(v for v in graph[atom, u] if v not in removed) for u in face]
                graph.remove_nodes_from(removed)
                graph.add_edges_from(((child, u), (child, v)) for u, v in cap_edges)
                graph.add_edges_from(zip(exterior, ((child, u) for u in ports)))
                grow(child, layers - 1)

    grow(1, depth)
    return embedded_map(graph)


@lru_cache(maxsize=None)
def extension(word):
    for center in product(COLORS, repeat=5):
        spokes = tuple(center[i - 1] ^ center[i] for i in range(5))
        if all(spokes):
            try:
                rim = cycle_extension(tuple(color for pair in zip(spokes, word) for color in pair))
            except AssertionError:
                continue
            return center + spokes + tuple(rim)
    raise AssertionError('The five-port word must extend across the cap')


class CapTrace:
    def __init__(self, graph):
        self.origin = graph.origin[:]
        self.darts = graph.darts[:]
        self.twin = graph.twin[:]
        self.rotation = graph.rotation[:]
        self.pending = deque(range(len(self.twin)))
        self.remaining = len(self.darts)
        self.moves = []
        self.checks = 0

    def pentagon(self, start):
        if self.twin[start] >= 0:
            ring = [start]
            dart = self.rotation[self.twin[start]]
            while dart != start and len(ring) < 5:
                ring.append(dart)
                dart = self.rotation[self.twin[dart]]
            if dart == start and len(ring) == 5:
                return ring
        return []

    def wheel(self, dart):
        self.checks += 1
        center = self.pentagon(dart)
        outside = [self.pentagon(self.twin[d]) for d in center]
        if not center or not all(outside):
            return None
        spokes = [face[1] for face in outside]
        rim = [d for face in outside for d in face[2:4]]
        inside = {self.origin[d] for d in center + rim}
        if len(inside) != 15:
            return None
        ports = tuple(next(d for d in self.darts[self.origin[outgoing]]
                           if d not in (self.twin[incoming], outgoing))
                      for _, _, incoming, outgoing, _ in outside)
        if any(self.origin[self.twin[d]] in inside for d in ports):
            return None
        return center + spokes + rim, ports

    def join(self, first, second):
        self.twin[first], self.twin[second] = second, first

    def add_pentagon(self, exterior):
        offset = len(self.twin)
        first_vertex = len(self.darts)
        self.twin.extend([-1] * 15)
        for i, outside in enumerate(exterior):
            left, right, port = range(offset + 3 * i, offset + 3 * i + 3)
            self.darts.append((left, right, port))
            self.origin.extend([first_vertex + i] * 3)
            self.rotation.extend((right, port, left))
            self.join(right, offset + 3 * ((i + 1) % 5))
            self.join(port, outside)
        return range(offset, offset + 15)

    def queue_neighborhood(self, seeds):
        frontier = {self.origin[d] for d in seeds}
        reached = frontier.copy()
        for _ in range(6):
            frontier = {self.origin[self.twin[d]] for v in frontier for d in self.darts[v]} - reached
            reached.update(frontier)
        self.pending.extend(d for v in sorted(reached) for d in self.darts[v])

    def replace_wheel(self, wheel):
        internal, ports = wheel
        edges = tuple((d, self.twin[d]) for d in internal)
        legs = tuple((d, self.twin[d]) for d in ports)
        for d, e in edges + legs:
            self.twin[d] = self.twin[e] = -1
        temporary = self.add_pentagon(e for _, e in legs)
        self.remaining -= 10
        return edges, legs, temporary

    def reduce(self):
        while self.pending and self.remaining > 20:
            wheel = self.wheel(self.pending.popleft())
            if wheel is not None:
                edges, legs, temporary = self.replace_wheel(wheel)
                self.queue_neighborhood(e for _, e in legs)
                self.moves.append((edges, legs, temporary))
        assert self.remaining == 20

    def restore_wheel(self, move, colors):
        internal, legs, temporary = move
        word = tuple(colors[e] for _, e in legs)
        for d in temporary:
            self.twin[d] = -1
        for (d, e), color in zip(internal + legs, extension(word) + word):
            self.join(d, e)
            colors[d] = colors[e] = color

    def color(self):
        for d, e in enumerate(self.twin):
            if e >= 0 and (wheel := self.wheel(d)) is not None:
                break
        else:
            raise AssertionError('Missing dodecahedral base')
        base_wheel = self.replace_wheel(wheel)
        prism = LiveFaces(self)
        assert sorted(map(len, prism.faces.values())) == [4, 4, 4, 4, 4, 5, 5]
        small_faces = prism.clean_small_faces()
        assert len(small_faces) == 3 and sorted(map(len, prism.faces.values())) == [2, 2, 2]
        colors = [0] * len(self.twin)
        for dart, color in theta_colors(prism).items():
            colors[dart] = color
        base_visits = sum(patch.lift(self, prism.twin, colors)[1] for patch in reversed(small_faces))
        assert prism.twin == self.twin
        self.restore_wheel(base_wheel, colors)
        for move in reversed(self.moves):
            self.restore_wheel(move, colors)
        return colors, len(small_faces) + 1, base_visits


def audit(depth):
    graph = branched_map(depth)
    trace = CapTrace(graph)
    trace.reduce()
    colors, base_moves, base_visits = trace.color()
    darts = len(graph.twin)
    assert trace.twin[:darts] == graph.twin and all(d < 0 for d in trace.twin[darts:])
    assert trace.rotation[:darts] == graph.rotation
    assert all(colors[d] == colors[e] for d, e in enumerate(graph.twin))
    assert all(sorted(colors[d] for d in incident) == list(COLORS) for incident in graph.darts)
    atoms = (1 << (depth + 1)) - 1
    assert len(graph.darts) == 10 * atoms + 10 and len(trace.moves) == atoms - 1
    return atoms, len(graph.darts), len(trace.moves), trace.checks, base_moves, base_visits, 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('depths', type=int, nargs='+')
    args = parser.parse_args()
    if any(depth < 0 for depth in args.depths):
        parser.error('depths must be nonnegative')
    print('depth atoms vertices cap_lifts candidate_checks base_moves base_visits cap_visits')
    for depth in args.depths:
        print(depth, *audit(depth), flush=True)
