"""Measure explicit adaptive Kempe visits on a postorder tree of diamonds."""

import argparse
from collections import defaultdict

from birkhoff_primal_patch import COLORS, DIAMOND
from compare_primal_starts import LiveFaces, theta_colors
from kempe_quadratic_necklace import (
    DIAMOND_FACES,
    DODECAHEDRON_FACES,
    LEFT,
    MARKED_EDGE,
    RIGHT,
    SIDE,
)
from rooted_theta_ears import PlaneMap


def build_map(height):
    """Put diamonds at internal nodes and dodecahedral 2-poles on the tree."""
    diamonds = (1 << height) - 1
    top_pole = 2 * diamonds + 2
    links = {}

    def connect(first, second):
        links[first] = second
        links[second] = first

    for port, target in zip(RIGHT, MARKED_EDGE):
        connect((1, port), (top_pole, target))
    for node in range(1, diamonds + 1):
        for child, ports in ((2 * node, LEFT), (2 * node + 1, SIDE)):
            if child <= diamonds:
                # Break just one of the two links to prevent a new square.
                buffer = top_pole + child - 1
                connect((node, ports[0]), (buffer, MARKED_EDGE[0]))
                connect((buffer, MARKED_EDGE[1]), (child, RIGHT[0]))
                connect((node, ports[1]), (child, RIGHT[1]))
            else:
                for port, target in zip(ports, MARKED_EDGE):
                    connect((node, port), (child, target))

    rotation = defaultdict(dict)
    cut_directions = (MARKED_EDGE, MARKED_EDGE[::-1])
    for piece in range(1, top_pole + diamonds):
        pole = piece > diamonds
        piece_faces = DODECAHEDRON_FACES if pole else DIAMOND_FACES
        for face in piece_faces:
            for u, v, w in zip(face[-1:] + face[:-1], face, face[1:] + face[:1]):
                previous = links[piece, v] if pole and (v, u) in cut_directions else (piece, u)
                following = links[piece, v] if pole and (v, w) in cut_directions else (piece, w)
                rotation[piece, v][previous] = following
    for vertex, outside in links.items():
        if vertex[0] <= diamonds:
            around = rotation[vertex]
            (previous, following), = around.items()
            around[following] = outside
            around[outside] = previous
    for around in rotation.values():
        if len(around) == 2:
            targets = set(around.values())
            missing_origin, = targets - around.keys()
            missing_target, = around.keys() - targets
            around[missing_origin] = missing_target
        assert len(around) == 3 and around.keys() == set(around.values())

    faces = []
    seen = set()
    for u, around in rotation.items():
        for v in around:
            start = (u, v)
            if start in seen:
                continue
            dart = start
            face = []
            while dart not in seen:
                a, b = dart
                face.append(dart)
                seen.add(dart)
                dart = (b, rotation[b][a])
            assert dart == start
            faces.append(face)
    return PlaneMap(faces)


def postorder(node, last):
    if node <= last:
        yield from postorder(2 * node, last)
        yield from postorder(2 * node + 1, last)
        yield node


def reduce_tree(graph, diamonds):
    live = LiveFaces(graph)
    assert live.shortest()[0] >= 5
    darts = {(graph.labels[u], graph.labels[graph.origin[graph.twin[d]]]): d
             for d, u in enumerate(graph.origin)}
    removed = []
    poles = (len(graph.labels) - 12 * diamonds) // 20
    pieces = list(postorder(1, diamonds)) + list(range(diamonds + 1, diamonds + poles + 1))
    for piece in pieces:
        central = piece <= diamonds
        u, v = (10, 11) if central else (0, 1)
        patch = live.diamond(darts[(piece, u), (piece, v)], hexagons=False)
        assert patch is not None
        assert {graph.labels[graph.origin[d]][0] for edge in patch.edges for d in edge} == {piece}
        if central:
            assert tuple(graph.labels[graph.origin[d]][1] for d, _ in patch.legs) == DIAMOND.ports
        live = live.cap(patch)
        assert live is not None
        removed.append((piece, patch))
        cleanup = live.clean_small_faces()
        if central:
            assert not cleanup
        else:
            assert {graph.labels[graph.origin[d]][0] for small in cleanup
                    for edge in small.edges for d in edge} == {piece}
            remaining = diamonds + poles - piece
            assert len(live.faces) == (10 * remaining + 2 if remaining else 3)
        removed.extend((piece, small) for small in cleanup)
    return live, removed


class RecordedColors(list):
    """Count actual changes to previously colored darts during each lift."""

    def __init__(self, darts):
        super().__init__([0] * darts)
        self.changes = 0

    def __setitem__(self, dart, color):
        self.changes += self[dart] not in (0, color)
        super().__setitem__(dart, color)


def audit(height):
    graph = build_map(height)
    diamonds = (1 << height) - 1
    assert len(graph.labels) == 52 * (1 << height) - 32
    live, removed = reduce_tree(graph, diamonds)
    twin = live.twin[:]
    colors = RecordedColors(len(graph.twin))
    for dart, color in theta_colors(live).items():
        colors[dart] = color

    total_visits = central_visits = central_changes = 0
    for piece, patch in reversed(removed):
        central = piece <= diamonds
        if central:
            assert len({colors[e] for _, e in patch.legs}) == 1
        colors.changes = 0
        rounds, visits = patch.lift(graph, twin, colors, adaptive=True)
        total_visits += visits
        if central:
            leaf_poles = 1 << (height - piece.bit_length())
            assert rounds == 1 and visits >= colors.changes >= 10 * leaf_poles
            central_visits += visits
            central_changes += colors.changes
    assert central_changes >= 10 * height * (1 << (height - 1))
    assert twin == graph.twin
    assert all(colors[d] == colors[e] for d, e in enumerate(twin))
    assert all(sorted(colors[d] for d in incident) == list(COLORS) for incident in graph.darts)
    return len(graph.labels), central_visits, central_changes, total_visits


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('heights', type=int, nargs='+', help='number of diamond levels')
    args = parser.parse_args()
    if any(height < 1 for height in args.heights):
        parser.error('each height must be positive')
    print('height vertices central_visits central_changes total_visits')
    for height in args.heights:
        print(height, *audit(height))
