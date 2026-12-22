"""Certify closed reductions for pentagons and hexagons ringed by hexagons."""

from collections import Counter

import networkx as nx

from birkhoff_primal_patch import COLORS, canonical, cap_words, certifies_decrease, pairings
from compare_primal_starts import LiveFaces, diamond_reduction
from primal_fullerene_replay import Replay, embedded_map, expand_face_cycles, read_wheel
from primal_fullerene_wheels import direct_words_edges, direct_words_ring, wheel_ranks


LENGTHS = (3,) * 5
PAIRED_PORTS = tuple((i, i + 1) for i in range(0, 10, 2))
PROOF = (
    (1, '1111233332', 1),
    (1, '1112211313', 3),
    (1, '1122112332', 1),
    (1, '1111122212', 3),
    (2, '1112233313', 1),
    (3, '1112222331', 3),
    (4, '1111122221', 2),
    (5, '1111111111', 2),
)


def symmetries(word):
    # Rotations by sectors and reflection preserving the pairs within sectors.
    for sign, offset in ((1, 0), (-1, 1)):
        for shift in range(offset, len(word), 2):
            yield tuple(word[(sign * i + shift) % len(word)] for i in range(len(word)))


def compact_certificate():
    direct = direct_words_edges(LENGTHS)
    assert direct == direct_words_ring(LENGTHS)
    ranks = dict.fromkeys(direct, 0)
    choices = {}
    for rank, representative, omitted in PROOF:
        lower = {word for word, value in ranks.items() if value < rank}
        for image in symmetries(tuple(map(int, representative))):
            palette = tuple(dict.fromkeys(image)) + tuple(c for c in COLORS if c not in image)
            word = canonical(image)
            if word not in ranks:
                excluded = palette.index(omitted) + 1
                pair = tuple(c for c in COLORS if c != excluded)
                assert certifies_decrease(word, pair, lower), (word, pair, rank)
                ranks[word] = rank
                choices[word] = excluded
    assert Counter(ranks[word] for word in cap_words((), PAIRED_PORTS)) == {0: 40, 5: 1}
    return ranks, choices


def close_wheel(graph, size):
    center = next((f for f, ring in enumerate(graph.boundaries) if len(ring) == size
                   and all(len(graph.boundaries[graph.face[graph.twin[d]]]) == 6 for d in ring)), None)
    if center is None:
        raise ValueError(f'No face of length {size} surrounded by hexagons')
    _, inside, ports, lengths = read_wheel(graph, center)
    assert lengths == (3,) * size and len(inside) == 4 * size
    twin = graph.twin[:]
    for u in inside:
        for d in graph.darts[u]:
            twin[d] = -1
    for d, e in zip(ports[::2], ports[1::2]):
        twin[d], twin[e] = e, d
    graph.verify(twin, len(graph.darts) - len(inside))
    closed, slots = LiveFaces(graph, twin).snapshot()
    return closed, slots, inside, ports


def reconstruct(graph, size, table=None):
    closed, slots, inside, ports = close_wheel(graph, size)
    details = diamond_reduction(closed, hexagons=True, adaptive=True, include_colors=True)
    if not details['colored']:
        return len(closed.darts), None
    replay = Replay(graph)
    replay.active.update(u for u in range(len(graph.darts)) if u not in inside)
    for d, c in zip(slots, details['colors']):
        replay.colors[d] = replay.colors[graph.twin[d]] = c
    if size == 5:
        assert table is not None
        rounds = replay.restore_wheel(inside, ports, LENGTHS, table=table)
    else:
        assert replay.fill(inside)
        rounds = 0
    replay.verify(range(len(graph.darts)))
    assert all(c == replay.colors[graph.twin[d]] for d, c in enumerate(replay.colors))
    return len(closed.darts), rounds


def verify_uniform(table):
    """Use a ten-cycle exterior whose first Kempe pairing is the hard one."""
    graph = nx.cycle_graph(15)
    graph.add_edges_from((15 + i, 15 + (i + 1) % 5) for i in range(5))
    graph.add_edges_from((15 + i, 3 * i) for i in range(5))
    graph.add_edges_from((20 + i, 20 + (i + 1) % 10) for i in range(10))
    graph.add_edges_from((20 + i, p) for i, p in enumerate(p for p in range(15) if p % 3))
    plane = embedded_map(graph)
    _, _, inside, ports = close_wheel(plane, 5)
    replay = Replay(plane)
    replay.active.update(plane.origin[d] for d in ports)
    for i, d in enumerate(ports):
        replay.colors[d] = replay.colors[plane.twin[d]] = 1
        u, v = plane.origin[d], plane.origin[ports[(i + 1) % 10]]
        e = next(e for e in plane.darts[u] if plane.origin[plane.twin[e]] == v)
        replay.colors[e] = replay.colors[plane.twin[e]] = 2 + i % 2
    rounds = replay.restore_wheel(inside, ports, LENGTHS, table=table)
    assert rounds > 1
    replay.verify(replay.active)
    assert len(replay.active) == 30
    return rounds


def main():
    table = compact_certificate()
    ranks, _ = wheel_ranks(LENGTHS)
    valid = [closure for closure in pairings(tuple(range(10))) if cap_words((), closure) <= ranks.keys()]
    assert valid == [PAIRED_PORTS] and len(ranks) == 1241
    print('Ranked words:', len(ranks), 'planar pairings certified:', len(valid))
    print('Hard uniform test rounds:', verify_uniform(table))
    print('center vertices reduced_vertices wheel_rounds')
    graph = embedded_map(nx.dodecahedral_graph())
    for _ in range(4):
        graph = expand_face_cycles(graph)
        size, rounds = reconstruct(graph, 5, table=table)
        print(5, len(graph.darts), size, rounds)
        if len(graph.darts) >= 180:
            size, rounds = reconstruct(graph, 6)
            print(6, len(graph.darts), size, rounds)


if __name__ == '__main__':
    main()
