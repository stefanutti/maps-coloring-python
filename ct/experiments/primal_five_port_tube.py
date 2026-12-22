"""Reduce a five-port nanotube to Theta and reinsert each annulus locally."""

import argparse
from collections import Counter
from dataclasses import dataclass

import networkx as nx

from birkhoff_primal_patch import COLORS, exterior_paths
from compare_primal_starts import LiveFaces, theta_colors
from primal_fullerene_replay import embedded_map


@dataclass(frozen=True)
class Annulus:
    rim: tuple
    entrances: tuple
    exits: tuple


def nanotube(rings):
    graph = nx.Graph()
    for cap in (0, 15 + 10 * rings):
        for i in range(5):
            following = (i + 1) % 5
            c, w, p = cap + i, cap + 5 + i, cap + 10 + i
            graph.add_edges_from(((c, cap + following), (c, w), (w, p),
                                  (p, cap + 5 + following)))
    previous = tuple(range(10, 15))
    for j in range(rings):
        first = 15 + 10 * j
        for i, u in enumerate(previous):
            left, right = first + 2 * i, first + 2 * i + 1
            graph.add_edges_from(((u, left), (left, right),
                                  (right, first + 2 * ((i + 1) % 5))))
        previous = tuple(range(first + 1, first + 10, 2))
    graph.add_edges_from(zip(previous, range(25 + 10 * rings, 30 + 10 * rings)))
    return embedded_map(graph)


def first_cap(graph):
    twin = graph.twin
    sizes = [len(face) for face in graph.boundaries]
    center = next((face for face in graph.boundaries if len(face) == 5
                   and all(sizes[graph.face[twin[d]]] == 5 for d in face)), None)
    if center is None:
        raise ValueError('No cap of six pentagons')
    rim = []
    for d in center:
        across = twin[d]
        neighbor = graph.boundaries[graph.face[across]]
        i = neighbor.index(across)
        rim.extend(graph.origin[neighbor[(i + j) % 5]] for j in (2, 3))
    vertices = set(rim) | {graph.origin[d] for d in center}
    ports = tuple(d for u in rim for d in graph.darts[u] if graph.origin[twin[d]] not in vertices)
    if len(vertices) != 15 or len(ports) != 5:
        raise ValueError('The cap is not a disk with five ports')
    return vertices, ports


def read_annuli(graph, seen, cap_ports):
    origin, twin = graph.origin, graph.twin
    neighbors = [{origin[twin[d]]: d for d in incident} for incident in graph.darts]
    if any(len(row) != 3 for row in neighbors):
        raise ValueError('The two caps and the annuli must be simple')
    entrances = tuple(twin[d] for d in cap_ports)
    layers = []
    while True:
        left = tuple(origin[d] for d in entrances)
        right = []
        rim, exits = [], []
        for u, v in zip(left, left[1:] + left[:1]):
            common = [w for w in neighbors[u] if w in neighbors[v] and w not in seen]
            if len(common) != 1:
                raise ValueError('The next cyclic layer is missing')
            w, = common
            first, second = neighbors[u][w], neighbors[w][v]
            rim.extend((first, second))
            right.append(w)
            exits.append(next(d for d in graph.darts[w] if d != twin[first] and d != second))
        layer_vertices = set(left) | set(right)
        if len(layer_vertices) != 10 or seen & layer_vertices:
            raise ValueError('A cyclic layer meets itself or an earlier layer')
        following = tuple(twin[d] for d in exits)
        centers = tuple(origin[d] for d in following)
        closes = len(set(centers)) == 5 and all(v in neighbors[u]
                                              for u, v in zip(centers, centers[1:] + centers[:1]))
        if closes:
            if len(seen | layer_vertices | set(centers)) != len(graph.darts):
                raise ValueError('The last cap does not exhaust the map')
            return layers, entrances
        layers.append(Annulus(tuple(rim), entrances, tuple(exits)))
        seen.update(layer_vertices)
        entrances = following


def cap_base(graph, twin):
    """Color the two remaining caps by the ordinary certified trace to Theta."""
    base = twin[:]
    live = LiveFaces(graph, twin)
    removed = live.clean_small_faces()
    while len(live.faces) > 3:
        for _, patch in live.diamonds(hexagons=True):
            reduced = live.cap(patch)
            if reduced is not None:
                break
        else:
            raise AssertionError('The fixed base must reduce to Theta')
        removed.append(patch)
        live = reduced
        removed.extend(live.clean_small_faces())
    colors = [0] * len(graph.twin)
    for d, c in theta_colors(live).items():
        colors[d] = c
    twin = live.twin
    visits = sum(patch.lift(graph, twin, colors)[1] for patch in reversed(removed))
    assert twin == base
    return twin, colors, len(removed), visits


def cycle_extension(word):
    for start in COLORS:
        color = start
        result = []
        for port_color in word:
            color ^= port_color
            result.append(color)
        if color == start and all(result):
            return result
    raise AssertionError('The two five-port words must extend across the annulus')


def restore_annulus(graph, twin, colors, cap_ports, layer):
    cut = tuple(colors[d] for d in cap_ports)
    counts = Counter(cut)
    assert sorted(counts.values()) == [1, 1, 3]
    pair = tuple(color for color in COLORS if counts[color] == 1)
    [(_, path)] = exterior_paths(graph, twin, colors, cap_ports, pair)
    for d in path:
        colors[d] ^= pair[0] ^ pair[1]
    local = cycle_extension(tuple(c for d, r in zip(cap_ports, cut) for c in (colors[d], r)))
    for d, color in zip(layer.rim, local):
        e = graph.twin[d]
        twin[d], twin[e] = e, d
        colors[d] = colors[e] = color
    for cap, entrance, exit, old_color in zip(cap_ports, layer.entrances, layer.exits, cut):
        other_side = twin[cap]
        assert graph.twin[exit] == other_side
        twin[cap], twin[entrance] = entrance, cap
        twin[exit], twin[other_side] = other_side, exit
        colors[entrance], colors[exit] = colors[cap], old_color
    return len(path)


def reconstruct(graph):
    seen, cap_ports = first_cap(graph)
    layers, right_ports = read_annuli(graph, seen, cap_ports)
    twin = graph.twin[:]
    for layer in layers:
        for d in layer.rim:
            for slot in graph.darts[graph.origin[d]]:
                twin[slot] = -1
    for a, b in zip(cap_ports, right_ports):
        twin[a], twin[b] = b, a
    graph.verify(twin, 30)
    twin, colors, base_moves, base_visits = cap_base(graph, twin)
    path_lengths = [restore_annulus(graph, twin, colors, cap_ports, layer)
                    for layer in reversed(layers)]
    assert twin == graph.twin
    assert all(colors[d] == colors[e] for d, e in enumerate(twin))
    assert all(sorted(colors[d] for d in incident) == list(COLORS) for incident in graph.darts)
    return len(layers), base_moves, base_visits, sum(path_lengths), max(path_lengths, default=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rings', type=int, nargs='+')
    args = parser.parse_args()
    if any(rings < 0 for rings in args.rings):
        parser.error('The number of rings must be nonnegative')
    print('rings vertices base_moves base_visits annulus_visits longest_annulus_visit')
    for rings in args.rings:
        graph = nanotube(rings)
        found, *counts = reconstruct(graph)
        assert found == rings
        print(rings, len(graph.darts), *counts, flush=True)


if __name__ == '__main__':
    main()
