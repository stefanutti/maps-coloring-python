"""Reproduce quadratic Kempe path visits in the primal diamond reconstruction."""

import argparse
from collections import defaultdict

from birkhoff_primal_patch import DIAMOND
from compare_primal_starts import LiveFaces, PlaneMap, diamond_reduction, theta_colors


DIAMOND_FACES = (
    (0, 1, 2, 3, 10), (11, 10, 3, 4, 5), (5, 6, 7, 8, 11), (8, 9, 0, 10, 11),
)
DODECAHEDRON_FACES = (
    (0, 1, 8, 9, 10), (0, 19, 3, 2, 1), (0, 10, 11, 18, 19), (1, 2, 6, 7, 8),
    (2, 3, 4, 5, 6), (3, 19, 18, 17, 4), (4, 17, 16, 15, 5), (5, 15, 14, 7, 6),
    (7, 14, 13, 9, 8), (9, 13, 12, 11, 10), (11, 12, 16, 17, 18), (12, 13, 14, 15, 16),
)
LEFT = (4, 9)
RIGHT = (1, 2)
SIDE = (6, 7)
MARKED_EDGE = (4, 5)


def build_map(diamonds):
    substitutions = {}

    def attach(first, first_ports, second, second_ports):
        for u, v in zip(first_ports, second_ports):
            substitutions[first, u] = (second, v)
            substitutions[second, v] = (first, u)

    for i in range(diamonds - 1):
        attach(i, RIGHT, i + 1, LEFT)
    attach(0, LEFT, diamonds, MARKED_EDGE)
    attach(diamonds - 1, RIGHT, diamonds + 1, MARKED_EDGE)
    for i in range(diamonds):
        attach(i, SIDE, diamonds + 2 + i, MARKED_EDGE)

    rotation = defaultdict(dict)
    cut_directions = (MARKED_EDGE, MARKED_EDGE[::-1])
    for i in range(2 * diamonds + 2):
        faces = DIAMOND_FACES if i < diamonds else DODECAHEDRON_FACES
        for face in faces:
            for u, v, w in zip(face[-1:] + face[:-1], face, face[1:] + face[:1]):
                previous = (i, u)
                following = (i, w)
                if i >= diamonds and (v, u) in cut_directions:
                    previous = substitutions[i, v]
                if i >= diamonds and (v, w) in cut_directions:
                    following = substitutions[i, v]
                rotation[i, v][previous] = following
        if i < diamonds:
            for v in DIAMOND.ports:
                around = rotation[i, v]
                previous, following = next(iter(around.items()))
                outside = substitutions[i, v]
                around[following] = outside
                around[outside] = previous
    for around in rotation.values():
        if len(around) == 2:
            missing_origin, = set(around.values()) - around.keys()
            missing_target, = around.keys() - set(around.values())
            around[missing_origin] = missing_target
        assert len(around) == 3 and around.keys() == set(around.values())

    faces = []
    seen = set()

    def trace_face(first, second):
        if (first, second) in seen:
            return
        u, v = first, second
        ring = []
        while (u, v) not in seen:
            ring.append((u, v))
            seen.add((u, v))
            u, v = v, rotation[v][u]
        assert (u, v) == ring[0]
        faces.append(ring)

    # Put the designated central darts before every competing facial dart.
    for i in range(diamonds):
        trace_face((i, 11), (i, 10))
    for i in range(diamonds, 2 * diamonds + 2):
        trace_face((i, 0), (i, 1))
    for u, around in rotation.items():
        for v in around:
            trace_face(u, v)
    return PlaneMap(faces)


def audit(diamonds):
    graph = build_map(diamonds)
    live = LiveFaces(graph)
    removed = []
    assert not live.clean_small_faces()
    component_of = [graph.labels[vertex][0] for vertex in graph.origin]
    for i in range(2 * diamonds + 2):
        _, patch = next(live.diamonds())
        assert {component_of[d] for edge in patch.edges for d in edge} == {i}
        live = live.cap(patch)
        assert live is not None
        removed.append(patch)
        cleanup = live.clean_small_faces()
        if i < diamonds:
            assert not cleanup
        else:
            assert {component_of[d] for p in cleanup for edge in p.edges for d in edge} == {i}
            remaining_poles = 2 * diamonds + 1 - i
            assert len(live.faces) == (10 * remaining_poles + 2 if remaining_poles else 3)
        removed.extend(cleanup)

    colors = [0] * len(graph.twin)
    for dart, color in theta_colors(live).items():
        colors[dart] = color
    twin = live.twin[:]
    total_visits = 0
    central_visits = 0
    central_writes = 0
    for patch in reversed(removed):
        component = component_of[patch.edges[0][0]]
        central = component < diamonds
        if central:
            before = list(colors)
        rounds, visits = patch.lift(graph, twin, colors)
        total_visits += visits
        if central:
            changed = sum(a != 0 and a != b for a, b in zip(before, colors))
            assert rounds == 1 and visits >= changed >= 10 * (component + 1)
            central_visits += visits
            central_writes += changed
    assert twin == graph.twin
    assert all(colors[d] == colors[e] for d, e in enumerate(twin))
    assert all(sorted(colors[d] for d in incident) == [1, 2, 3] for incident in graph.darts)

    result = diamond_reduction(graph)
    assert result['colored'] and result['moves'][15] == 2 * diamonds + 2
    assert result['kempe_dart_visits'] == total_visits
    probed = diamond_reduction(graph, probe=True)
    adaptive = diamond_reduction(graph, adaptive=True)
    assert probed['colored'] and probed['moves'] == result['moves']
    assert adaptive['colored'] and adaptive['moves'] == result['moves']
    return (len(graph.labels), central_visits, central_writes, total_visits,
            probed['kempe_dart_visits'], adaptive['kempe_dart_visits'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('diamonds', type=int, nargs='+', help='number of central diamonds')
    args = parser.parse_args()
    if any(size < 1 for size in args.diamonds):
        parser.error('each number of diamonds must be positive')
    print('diamonds vertices central_visits central_writes total_visits probed_visits adaptive_visits')
    for size in args.diamonds:
        print(size, *audit(size))
