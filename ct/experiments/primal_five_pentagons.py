"""Certify pentagonal and hexagonal wheels with one large sector omitted."""

from collections import Counter
from functools import cache
from itertools import accumulate, product

from birkhoff_primal_patch import (COLORS, PAIRS, canonical, certifies_decrease,
                                    exterior_paths, pairings, switches)
from primal_fullerene_replay import Replay, heptagon_barrel, strip_trace
from primal_fullerene_wheels import boundary_words


PATTERNS = ((2, 2, 2, 2), (2, 2, 3, 2), (2, 3, 3, 2))


def discharging_patterns():
    for sectors in (4, 5):
        for lengths in product((2, 3), repeat=sectors):
            if lengths.count(2) >= 3 and lengths <= lengths[::-1]:
                yield lengths


def fan(lengths):
    # The central vertices v_i have labels i and the chain vertices b_i labels center+i.
    center = len(lengths) + 1
    last = center + sum(lengths)
    ribs = tuple(accumulate(lengths, initial=center))
    spokes = tuple(zip((*range(1, center), 0), ribs))
    ports = tuple(b for b in range(center, last + 1) if b not in ribs[1:-1])
    edges = tuple((v, (v + 1) % center) for v in range(center))
    edges += tuple((b, b + 1) for b in range(center, last)) + spokes
    return last, spokes, ports, edges


def direct_words_edges(last, ports, edges):
    used = [set() for _ in range(last + 1)]
    direct = set()

    def visit(i):
        if i == len(edges):
            word = tuple(next(c for c in COLORS if c not in used[p]) for p in ports)
            direct.add(canonical(word))
        else:
            u, v = edges[i]
            for color in COLORS:
                if color not in used[u] and color not in used[v]:
                    used[u].add(color)
                    used[v].add(color)
                    visit(i + 1)
                    used[u].remove(color)
                    used[v].remove(color)

    visit(0)
    return direct


def direct_words_chain(last, spokes, ports, words):
    """The center cycle and the boundary word force every chain color by XOR."""
    first = len(spokes)
    centers = tuple(cycle for cycle in product(COLORS, repeat=first)
                    if all(color != cycle[i - 1] for i, color in enumerate(cycle)))
    direct = set()
    for word in words:
        port_colors = dict(zip(ports, word))
        for cycle in centers:
            spoke_colors = {w: cycle[v - 1] ^ cycle[v] for v, w in spokes}
            chain = [port_colors[first] ^ spoke_colors[first]]
            for w in range(first + 1, last):
                third = port_colors[w] if w in port_colors else spoke_colors[w]
                chain.append(chain[-1] ^ third)
            if all(chain) and chain[-1] == port_colors[last] ^ spoke_colors[last]:
                direct.add(word)
                break
    return direct


@cache
def certificate(lengths=PATTERNS[0]):
    last, spokes, ports, edges = fan(lengths)
    words = set(boundary_words(len(ports)).values())
    direct = direct_words_edges(last, ports, edges)
    assert direct == direct_words_chain(last, spokes, ports, words)
    ranks = dict.fromkeys(direct, 0)
    choices = {}
    while words != ranks.keys():
        added = {}
        for word in words - ranks.keys():
            for pair in PAIRS:
                if certifies_decrease(word, pair, ranks):
                    added[word] = pair
                    break
        assert added, ("Unranked words", words - ranks.keys())
        ranks.update(dict.fromkeys(added, max(ranks.values()) + 1))
        choices.update(added)
    return ranks, choices


def five_pentagon_block(graph):
    """Read the labelled block and its ports in exterior contour order."""
    for face, ring in enumerate(graph.boundaries):
        facing = [graph.face[graph.twin[d]] for d in ring]
        sizes = [len(graph.boundaries[f]) for f in facing]
        if len(ring) == 5 and sum(size >= 7 for size in sizes) == 1:
            omitted = sizes.index(max(sizes))
            neighbors = sizes[omitted + 1:] + sizes[:omitted]
            lengths = tuple(size - 3 for size in neighbors)
            if min(lengths, lengths[::-1]) in PATTERNS:
                central = ring[omitted:] + ring[:omitted]
                break
    else:
        raise ValueError("No certified pentagonal wheel with one large sector")

    marked = {face}
    chain = []
    for d in central[1:]:
        opposite = graph.twin[d]
        neighbor = graph.face[opposite]
        marked.add(neighbor)
        ring = graph.boundaries[neighbor]
        start = ring.index(opposite)
        ring = ring[start:] + ring[:start]
        segment = [graph.origin[e] for e in ring[2:]]
        if chain:
            assert chain[-1] == segment[0]
        chain.extend(segment if not chain else segment[1:])

    vertices = [graph.origin[d] for d in central] + chain
    index = {v: i for i, v in enumerate(vertices)}
    last, _, port_vertices, edges = fan(lengths)
    assert len(index) == len(vertices) == last + 1
    inside = set(index)
    internal = {frozenset((index[v], index[w])) for v in vertices for d in graph.darts[v]
                if (w := graph.origin[graph.twin[d]]) in inside}
    assert internal == set(map(frozenset, edges))
    ports = tuple(graph.twin[d] for i in port_vertices for d in graph.darts[vertices[i]]
                  if graph.origin[graph.twin[d]] not in inside)
    assert len(ports) == len(port_vertices)
    return marked, inside, ports, lengths


def restore_block(replay, inside, ports, lengths):
    ranks, choices = certificate(lengths)
    graph = replay.graph
    rounds = 0
    while True:
        word = tuple(replay.colors[d] for d in ports)
        normalized = canonical(word)
        rank = ranks[normalized]
        if rank == 0:
            if not replay.fill(inside):
                raise AssertionError("A rank-zero block must extend")
            return rounds
        palette = tuple(dict.fromkeys(word)) + tuple(c for c in COLORS if c not in word)
        pair = tuple(palette[c - 1] for c in choices[normalized])
        paths = exterior_paths(graph, graph.twin, replay.colors, ports, pair)
        matching = tuple(endpoints for endpoints, _ in paths)
        endpoints = tuple(i for i, color in enumerate(word) if color in pair)
        assert matching in pairings(endpoints)
        selected = next(use for use, after in switches(word, pair, matching)
                        if ranks[canonical(after)] < rank)
        for use, (_, darts) in zip(selected, paths):
            if use:
                edges = {min(d, graph.twin[d]) for d in darts}
                replay.swap(edges, pair[0] ^ pair[1])
        rounds += 1


def reconstruct_five_pentagons(graph):
    """Reconstruct a map whose certified seed omits the large wheel sector."""
    marked, inside, ports, lengths = five_pentagon_block(graph)
    trace = strip_trace(graph, marked, inside)
    replay = Replay(graph)
    strip_switches = sum(replay.restore_strip(strip) for strip in reversed(trace))
    assert replay.active == set(range(len(graph.darts))) - inside
    block_rounds = restore_block(replay, inside, ports, lengths)
    assert len(replay.active) == len(graph.darts)
    replay.verify(replay.active)
    assert all(color == replay.colors[graph.twin[d]] for d, color in enumerate(replay.colors))
    return replay.colors, len(trace), strip_switches, block_rounds


def main():
    for lengths in dict.fromkeys((*PATTERNS, *discharging_patterns())):
        ranks, _ = certificate(lengths)
        counts = Counter(ranks.values())
        print("Center:", len(lengths) + 1, "neighbors:", tuple(size + 3 for size in lengths), "rank counts:",
              *(counts[i] for i in range(len(counts))))
    graph = heptagon_barrel()
    _, strips, strip_switches, block_rounds = reconstruct_five_pentagons(graph)
    print(f"Heptagon barrel: {len(graph.darts)} vertices, {strips} strips, "
          f"{strip_switches} strip switches, {block_rounds} block rounds")


if __name__ == "__main__":
    main()
