"""Replay large wheels on maps built in the primal or on colored oracles."""

import argparse
from collections import Counter
from itertools import combinations, islice
import json
from pathlib import Path

import networkx as nx

from birkhoff_primal_patch import COLORS, canonical
from compare_primal_starts import diamond_reduction
from primal_fullerene_replay import Replay, face_edges, read_wheel
from primal_fullerene_wheels import certificate
from rooted_theta_ears import PlaneMap


# Each move gives the face index and the indices of its two subdivided sides.
TRACES = {
    7: ((1, 0, 3), (16, 1, 4), (5, 2, 5), (3, 2, 5), (15, 1, 4),
        (5, 1, 4), (6, 2, 5), (5, 2, 5), (4, 1, 4), (21, 1, 4)),
    8: ((1, 0, 3), (9, 1, 4), (8, 1, 4), (6, 1, 4), (8, 1, 4),
        (4, 1, 4), (1, 1, 4), (15, 2, 5)),
}


def example_map(size, moves):
    """Split faces of a barrel consisting of two caps and an annulus."""
    a = tuple(4 * i for i in range(size))
    b = tuple(v + 1 for v in a)
    c = tuple(v + 2 for v in a)
    d = tuple(v + 3 for v in a)
    faces = [a, d[::-1]]
    for i in range(size):
        j = (i + 1) % size
        faces.extend(((a[j], a[i], b[i], c[i], b[j]),
                      (d[i], d[j], c[j], b[j], c[i])))

    for step, (center, left, right) in enumerate(moves):
        owner = {arc: f for f, ring in enumerate(faces) for arc in face_edges(ring)}
        ring = faces[center]
        x = 4 * size + 2 * step
        y = x + 1
        for i, vertex in ((left, x), (right, y)):
            u, v = ring[i], ring[(i + 1) % len(ring)]
            opposite = owner[v, u]
            other = faces[opposite]
            after = other.index(v) + 1
            faces[opposite] = other[:after] + (vertex,) + other[after:]
        faces[center] = (x,) + ring[left + 1:right + 1] + (y,)
        faces.append((y,) + ring[right + 1:] + ring[:left + 1] + (x,))

    large = [ring for ring in faces if len(ring) > 6]
    assert sorted(map(len, large)) == [7, 7, 7, 7, size]
    assert len({v for ring in large for v in ring}) == sum(map(len, large))
    return PlaneMap([face_edges(ring) for ring in faces])


def verify_cyclic_cuts(graph):
    """Check face witnesses for short cyclic cuts and nontrivial cuts of size five."""
    network = nx.DiGraph()
    network.add_edges_from((graph.origin[d], graph.origin[e], {"capacity": 1})
                           for d, e in enumerate(graph.twin))
    assert len(network.edges) == len(graph.twin)
    assert all(not set(network[u]).intersection(network[v]) for u, v in network.edges)
    assert all(len(set(network[u]).intersection(network[v])) <= 1
               for u, v in combinations(network, 2))
    faces = [frozenset(graph.origin[d] for d in ring) for ring in graph.boundaries]
    assert min(map(len, faces)) == 5

    # Each cyclic side of a minimal cut contains a face. To witness a side
    # larger than a pentagon, adjoin one neighbor when the face has size five.
    extended = {face for face in faces if len(face) > 5}
    for face in faces:
        if len(face) == 5:
            exterior = {v for u in face for v in network[u]} - face
            extended.update(face | {v} for v in exterior)

    checks = []
    capacity = len(network)
    for lower_bound, witnesses in ((5, faces), (6, extended)):
        count = 0
        for left, right in combinations(witnesses, 2):
            if left.isdisjoint(right):
                network.add_edges_from((-1, v, {"capacity": capacity}) for v in left)
                network.add_edges_from((v, -2, {"capacity": capacity}) for v in right)
                value = nx.minimum_cut_value(network, -1, -2, cutoff=lower_bound,
                                             flow_func=nx.algorithms.flow.edmonds_karp)
                assert value >= lower_bound, (left, right, value)
                network.remove_nodes_from((-1, -2))
                count += 1
        checks.append(count)
    return tuple(checks)


def close_wheel(graph):
    """Replace the wheel at the first face by a cycle in contour order."""
    marked, inside, ports, lengths = read_wheel(graph, 0)
    cap_at = {d: len(graph.darts) + i for i, d in enumerate(ports)}
    faces = [face_edges(tuple(cap_at.values()))]
    for f, ring in enumerate(graph.boundaries):
        if f not in marked:
            boundary = []
            for d in ring:
                e = graph.twin[d]
                u, v = graph.origin[d], graph.origin[e]
                if u not in inside:
                    boundary.append(u)
                    if v in inside:
                        boundary.append(cap_at[d])
                elif v not in inside:
                    boundary.append(cap_at[e])
            faces.append(face_edges(boundary))
    closed = PlaneMap(faces)
    assert len(closed.darts) == len(graph.darts) - 2 * len(lengths)
    return closed, inside, ports, lengths, cap_at


def reconstruct(graph):
    closed, inside, ports, lengths, cap_at = close_wheel(graph)
    result = diamond_reduction(closed, hexagons=True, adaptive=True, include_colors=True)
    assert result["colored"]
    labels = [closed.labels[v] for v in closed.origin]
    by_ends = {(labels[d], labels[e]): result["colors"][d] for d, e in enumerate(closed.twin)}
    replay = Replay(graph)
    replay.active.update(set(range(len(graph.darts))) - inside)
    for u in replay.active:
        for d in graph.darts[u]:
            e = graph.twin[d]
            v = cap_at.get(d, graph.origin[e])
            replay.colors[d] = replay.colors[e] = by_ends[u, v]
    replay.verify(replay.active)
    rounds = replay.restore_wheel(inside, ports, lengths)
    replay.verify(range(len(graph.darts)))
    assert all(replay.colors[d] == replay.colors[e] for d, e in enumerate(graph.twin))
    return len(closed.darts), rounds


def oracle_trials(path, limit):
    palette = {"red": 1, "green": 2, "blue": 3}
    sizes_found = Counter()
    initial_ranks = Counter()
    wheel_rounds = Counter()
    with path.open() as stream:
        for number, line in enumerate(islice(stream, limit), 1):
            faces = json.loads(line)
            graph = PlaneMap([[edge[:2] for edge in face] for face in faces])
            sizes = [len(face) for face in graph.boundaries]
            for seed, center in enumerate(sizes):
                if center not in (7, 8):
                    continue
                adjacent = [sizes[graph.face[graph.twin[d]]] for d in graph.boundaries[seed]]
                if adjacent.count(5) < 4 or set(adjacent) - {5, 6}:
                    continue
                try:
                    _, inside, ports, lengths = read_wheel(graph, seed)
                except AssertionError:
                    # The oracle need not satisfy the hypotheses of the wheel geometry.
                    continue
                sizes_found[center] += 1
                outside = Replay(graph)
                outside.active = set(range(len(graph.darts))) - inside
                outside.colors = [palette[edge[2]] for face in faces for edge in face]
                for d, e in enumerate(graph.twin):
                    if graph.origin[d] in inside and graph.origin[e] in inside:
                        outside.colors[d] = 0

                table = certificate(lengths)
                for trial in range(5):
                    if trial:
                        start = ports[(number + trial) % len(ports)]
                        others = [color for color in COLORS if color != outside.colors[start]]
                        omitted = others[(trial + 1) % 2]
                        pair = tuple(color for color in COLORS if color != omitted)
                        _, walk = outside.follow(start, pair)
                        outside.swap(walk, omitted)
                    replay = Replay(graph)
                    replay.active = outside.active.copy()
                    replay.colors = outside.colors[:]
                    word = canonical(tuple(replay.colors[d] for d in ports))
                    initial_ranks[table[0][word]] += 1
                    wheel_rounds[replay.restore_wheel(inside, ports, lengths, table=table)] += 1
                    replay.verify(range(len(graph.darts)))
                    assert all(replay.colors[d] == replay.colors[e] for d, e in enumerate(graph.twin))
            print(number, sorted(sizes_found.items()), sorted(initial_ranks.items()),
                  sorted(wheel_rounds.items()), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--oracle", type=Path, help="stress test wheel lifts on colored maps")
    parser.add_argument("--limit", type=int, default=3, help="number of maps to read from the oracle")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    if args.oracle is not None:
        print("map wheels_by_center initial_ranks wheel_rounds (cumulative)")
        oracle_trials(args.oracle, args.limit)
        return
    print("center vertices reduced_vertices face_pairs extended_pairs wheel_rounds")
    for size, moves in TRACES.items():
        graph = example_map(size, moves)
        face_pairs, extended_pairs = verify_cyclic_cuts(graph)
        closed, rounds = reconstruct(graph)
        print(size, len(graph.darts), closed, face_pairs, extended_pairs, rounds)


if __name__ == "__main__":
    main()
