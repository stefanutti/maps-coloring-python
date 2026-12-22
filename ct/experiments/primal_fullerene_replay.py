"""Reconstruct Tait colorings from the empty map using certified wheels."""

from collections import deque

import networkx as nx

from birkhoff_primal_patch import COLORS, canonical, pairings, switches
from primal_fullerene_wheels import certificate
from rooted_theta_ears import PlaneMap


def face_edges(vertices):
    return list(zip(vertices, vertices[1:] + vertices[:1]))


def embedded_map(graph):
    planar, embedding = nx.check_planarity(graph)
    assert planar
    visited = set()
    faces = []
    for u, v in embedding.edges():
        if (u, v) not in visited:
            faces.append(face_edges(embedding.traverse_face(u, v, mark_half_edges=visited)))
    return PlaneMap(faces)


def heptagon_barrel():
    """Two heptagons joined by an annulus of fourteen pentagons."""
    graph = nx.Graph()
    for i in range(7):
        a, b, c, d = range(4 * i, 4 * i + 4)
        neighbor = 4 * ((i + 1) % 7)
        graph.add_edges_from(((a, neighbor), (d, neighbor + 3), (b, c),
                              (c, neighbor + 1), (a, b), (c, d)))
    return embedded_map(graph)


def expand_face_cycles(graph):
    """Place one vertex on each side of each edge and join the face tracks."""
    faces = [face_edges(ring) for ring in graph.boundaries]
    for incident in graph.darts:
        ring = []
        dart = incident[0]
        for _ in range(3):
            previous = graph.rotation[graph.rotation[dart]]
            ring.extend((dart, graph.twin[previous]))
            dart = previous
        faces.append(face_edges(ring))
    return PlaneMap(faces)


def wheel(graph):
    """Locate a certified wheel and read its exterior legs in contour order."""
    facing = [[graph.face[graph.twin[d]] for d in ring] for ring in graph.boundaries]
    sizes = [len(ring) for ring in graph.boundaries]
    seed = next((f for d in (6, 5) for f, size in enumerate(sizes)
                 if size == d and all(sizes[g] in (5, 6) for g in facing[f])
                 and any(sizes[g] == 5 for g in facing[f])), None)
    if seed is None:
        raise ValueError("No certified wheel")
    return read_wheel(graph, seed)


def read_wheel(graph, seed):
    central = graph.boundaries[seed]
    adjacent = [graph.face[graph.twin[d]] for d in central]
    boundary = []
    lengths = []
    for dart, f in zip(central, adjacent):
        ring = graph.boundaries[f]
        reverse = ring.index(graph.twin[dart])
        ring = ring[reverse:] + ring[:reverse]
        boundary.extend(graph.origin[d] for d in ring[2:-1])
        lengths.append(len(ring) - 3)
    inside = set(boundary) | {graph.origin[d] for d in central}
    assert len(inside) == len(central) + sum(lengths)
    ports = tuple(graph.twin[d] for v in boundary for d in graph.darts[v]
                  if graph.origin[graph.twin[d]] not in inside)
    assert len(ports) == sum(lengths) - len(central)
    assert set(ports) == {d for d, v in enumerate(graph.origin)
                         if v not in inside and graph.origin[graph.twin[d]] in inside}
    return {seed, *adjacent}, inside, ports, tuple(lengths)


def strip_trace(graph, marked, inside):
    pending = set(range(len(graph.darts))) - inside
    trace = []
    faces = [tuple(graph.origin[d] for d in ring) for ring in graph.boundaries]
    remaining = [sum(v in pending for v in vertices) for vertices in faces]
    ready = deque(f for f, vertices in enumerate(faces)
                  if len(vertices) <= 6 and f not in marked and remaining[f] <= 3)
    while ready:
        f = ready.popleft()
        marked.add(f)
        strip = tuple(v for v in faces[f] if v in pending)
        if strip:
            trace.append(strip)
        for v in strip:
            pending.remove(v)
            for d in graph.darts[v]:
                g = graph.face[d]
                remaining[g] -= 1
                if remaining[g] == 3 and g not in marked and len(faces[g]) <= 6:
                    ready.append(g)
    assert not pending, "The open reduction stopped"
    return trace


class Replay:
    def __init__(self, graph):
        self.graph = graph
        self.active = set()
        self.colors = [0] * len(graph.twin)

    def fill(self, incoming):
        """Assign the edges of a restored strip or a rank-zero wheel."""
        graph, colors = self.graph, self.colors
        edges = sorted({min(d, graph.twin[d]) for v in incoming
                        for d in graph.darts[v] if not colors[d]})
        used = {v: {colors[d] for d in graph.darts[v] if colors[d]} for v in incoming}

        def place(i):
            if i == len(edges):
                return True
            dart = edges[i]
            twin = graph.twin[dart]
            endpoints = [u for u in (graph.origin[dart], graph.origin[twin]) if u in incoming]
            for color in COLORS:
                if all(color not in used[u] for u in endpoints):
                    colors[dart] = colors[twin] = color
                    for u in endpoints:
                        used[u].add(color)
                    if place(i + 1):
                        return True
                    for u in endpoints:
                        used[u].remove(color)
                    colors[dart] = colors[twin] = 0
            return False

        filled = place(0)
        if filled:
            self.active.update(incoming)
            self.verify(incoming)
        return filled

    def follow(self, start, pair):
        graph = self.graph
        dart = start
        path = [min(dart, graph.twin[dart])]
        while True:
            assert graph.origin[dart] in self.active
            next_dart = next(d for d in graph.darts[graph.origin[dart]]
                             if d != dart and self.colors[d] in pair)
            dart = graph.twin[next_dart]
            path.append(min(next_dart, dart))
            if graph.origin[dart] not in self.active:
                return next_dart, path

    def swap(self, path, delta):
        for dart in path:
            self.colors[dart] ^= delta
            self.colors[self.graph.twin[dart]] = self.colors[dart]

    def restore_strip(self, strip):
        if self.fill(strip):
            return 0
        graph = self.graph
        cut = {graph.twin[d] for v in strip for d in graph.darts[v]
               if graph.origin[graph.twin[d]] in self.active}
        pair = {self.colors[d] for d in cut}
        assert len(strip) == 3 and len(cut) == 3 and len(pair) == 2
        for start in sorted(cut):
            end, path = self.follow(start, pair)
            if end not in cut:
                self.swap(path, next(color for color in COLORS if color not in pair))
                if not self.fill(strip):
                    raise AssertionError("The switched strip must extend")
                return 1
        raise AssertionError("No Kempe path leaves the strip's three ports")

    def restore_wheel(self, inside, ports, lengths, *, table=None):
        ranks, choices = certificate(lengths) if table is None else table
        indices = {dart: i for i, dart in enumerate(ports)}
        rounds = 0
        while True:
            word = tuple(self.colors[d] for d in ports)
            normalized = canonical(word)
            rank = ranks[normalized]
            if rank == 0:
                if not self.fill(inside):
                    raise AssertionError("A rank-zero wheel must extend")
                return rounds
            palette = tuple(dict.fromkeys(word)) + tuple(c for c in COLORS if c not in word)
            delta = palette[choices[normalized] - 1]
            pair = tuple(color for color in COLORS if color != delta)
            endpoints = tuple(i for i, color in enumerate(word) if color in pair)
            seen = set()
            matching, paths = [], []
            for i in endpoints:
                if i not in seen:
                    end, path = self.follow(ports[i], pair)
                    j = indices[end]
                    seen.update((i, j))
                    matching.append((i, j))
                    paths.append(path)
            assert tuple(matching) in pairings(endpoints)
            selected = next(use for use, after in switches(word, pair, matching)
                            if ranks.get(canonical(after), rank) < rank)
            for use, path in zip(selected, paths):
                if use:
                    self.swap(path, delta)
            rounds += 1

    def verify(self, vertices):
        assert all({self.colors[d] for d in self.graph.darts[v]} == set(COLORS) for v in vertices)


def reconstruct(graph):
    """Return the colors on original darts and the move counts for a supported plane map."""
    marked, inside, ports, lengths = wheel(graph)
    trace = strip_trace(graph, marked, inside)
    replay = Replay(graph)
    strip_switches = sum(replay.restore_strip(strip) for strip in reversed(trace))
    assert replay.active == set(range(len(graph.darts))) - inside
    wheel_rounds = replay.restore_wheel(inside, ports, lengths)
    assert len(replay.active) == len(graph.darts)
    replay.verify(range(len(graph.darts)))
    assert all(color == replay.colors[graph.twin[d]] for d, color in enumerate(replay.colors))
    return replay.colors, len(trace), strip_switches, wheel_rounds


def main():
    maps = [embedded_map(nx.dodecahedral_graph())]
    for _ in range(4):
        maps.append(expand_face_cycles(maps[-1]))
    maps.append(expand_face_cycles(heptagon_barrel()))
    header = "Vertices | Faces | Isolated pentagons | Strip moves | Strip switches | Wheel rounds"
    print(header)
    for graph in maps:
        _, strip_moves, strip_switches, wheel_rounds = reconstruct(graph)
        isolated = sum(len(ring) == 5 and all(len(graph.boundaries[graph.face[graph.twin[d]]]) == 6
                                              for d in ring) for ring in graph.boundaries)
        counts = (len(graph.darts), len(graph.boundaries), isolated, strip_moves, strip_switches, wheel_rounds)
        print(" | ".join(map(str, counts)))


if __name__ == "__main__":
    main()
