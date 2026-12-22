"""Primal boundary certificates for the Birkhoff diamond and its F6 variant."""

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, permutations, product


COLORS = (1, 2, 3)
PAIRS = tuple(combinations(COLORS, 2))


@dataclass(frozen=True)
class Template:
    boundary: int
    inner_neighbors: tuple

    @property
    def ports(self):
        return tuple(v for v in range(self.boundary) if v not in self.inner_neighbors)

    @property
    def edges(self):
        x, y = self.boundary, self.boundary + 1
        a, b, c, d = self.inner_neighbors
        return tuple((v, (v + 1) % self.boundary) for v in range(self.boundary)) + (
            (x, a), (x, b), (x, y), (y, c), (y, d),
        )


DIAMOND = Template(10, (0, 3, 5, 8))
HEXAGON_A = Template(11, (0, 3, 5, 8))
HEXAGON_B = Template(11, (0, 3, 6, 9))


def canonical(word):
    order = dict.fromkeys(word)
    rename = dict(zip(order, COLORS))
    return tuple(rename[c] for c in word)


@lru_cache(maxsize=None)
def pairings(ports):
    """List the noncrossing perfect pairings in the cyclic terminal order."""
    if not ports:
        return ((),)
    return tuple(((ports[0], ports[i]),) + left + right
                 for i in range(1, len(ports), 2)
                 for left in pairings(ports[1:i])
                 for right in pairings(ports[i + 1:]))


@lru_cache(maxsize=None)
def caps(size):
    """The possible planar pairings, with one interior cubic vertex for seven ports."""
    ports = tuple(range(size))
    if size == 6:
        return tuple(((), pairing) for pairing in pairings(ports))
    assert size == 7
    return tuple(((a, b, c), first + second + third)
                 for a, b, c in combinations(ports, 3)
                 for first in pairings(ports[a + 1:b])
                 for second in pairings(ports[b + 1:c])
                 for third in pairings(ports[c + 1:] + ports[:a]))


def switches(word, pair, paths):
    for selected in product((False, True), repeat=len(paths)):
        changed = list(word)
        for use, path in zip(selected, paths):
            if use:
                for port in path:
                    changed[port] ^= pair[0] ^ pair[1]
        yield selected, tuple(changed)


def certifies_decrease(word, pair, lower):
    endpoints = tuple(i for i, c in enumerate(word) if c in pair)
    return (len(endpoints) >= 4 and
            all(any(canonical(after) in lower for _, after in switches(word, pair, paths))
                for paths in pairings(endpoints)))


@lru_cache(maxsize=None)
def certificate(template):
    """Compute direct extensions, then rank every boundary word by Kempe switches."""
    edges = template.edges
    ports = template.ports
    used = [set() for _ in range(template.boundary + 2)]
    extension = {}

    def visit(i, internal):
        if i == len(edges):
            boundary = tuple(next(c for c in COLORS if c not in used[u]) for u in ports)
            extension.setdefault(canonical(boundary), rename_extension(boundary, internal))
        else:
            u, v = edges[i]
            for c in COLORS:
                if c not in used[u] and c not in used[v]:
                    used[u].add(c)
                    used[v].add(c)
                    internal.append(c)
                    visit(i + 1, internal)
                    internal.pop()
                    used[u].remove(c)
                    used[v].remove(c)

    visit(0, [])
    parity = len(ports) % 2
    words = {canonical(word) for word in product(COLORS, repeat=len(ports))
             if all(word.count(c) % 2 == parity for c in COLORS)}
    assert len(words) == (31 if parity == 0 else 91) and extension.keys() <= words
    ranks = {word: 0 for word in extension}
    choices = {}
    while ranks.keys() != words:
        added = {}
        for word in sorted(words - ranks.keys()):
            for pair in PAIRS:
                if certifies_decrease(word, pair, ranks):
                    added[word] = pair
                    break
        assert added, 'Some even boundary words are outside the certificate'
        ranks.update(dict.fromkeys(added, max(ranks.values()) + 1))
        choices.update(added)
    return extension, ranks, choices


@lru_cache(maxsize=None)
def decreasing_pairs(template, word):
    _, ranks, _ = certificate(template)
    lower = {w for w, rank in ranks.items() if rank < ranks[word]}
    return tuple(pair for pair in PAIRS if certifies_decrease(word, pair, lower))


def rename_extension(boundary, internal):
    rename = dict(zip(dict.fromkeys(boundary), COLORS))
    rename.update(zip((c for c in COLORS if c not in rename), COLORS[len(rename):]))
    return tuple(rename[c] for c in internal)


def cap_words(triple, pairing):
    words = set()
    for pair_colors in product(COLORS, repeat=len(pairing)):
        for star_colors in permutations(COLORS) if triple else ((),):
            word = [0] * (len(triple) + 2 * len(pairing))
            for c, (a, b) in zip(pair_colors, pairing):
                word[a] = word[b] = c
            for c, i in zip(star_colors, triple):
                word[i] = c
            words.add(canonical(word))
    return words


@lru_cache(maxsize=None)
def caps_by_rank(template):
    """Rank closures by worst boundary rank and by how many words need a switch."""
    _, ranks, _ = certificate(template)

    def priority(cap):
        values = [ranks[word] for word in cap_words(*cap)]
        return max(values), sum(rank > 0 for rank in values)

    return tuple(sorted(caps(len(template.ports)), key=priority))


def next_in_pair(graph, colors, d, pair):
    return next(e for e in graph.darts[graph.origin[d]] if d != e and colors[e] in pair)


def exterior_paths(graph, twin, colors, exterior, pair):
    """Find the true two-color paths in the outside, starting at cut darts."""
    port_of = {d: i for i, d in enumerate(exterior)}
    reached = set()
    paths = []
    for i, d in enumerate(exterior):
        if i in reached or colors[d] not in pair:
            continue
        slots = [d]
        while True:
            d = next_in_pair(graph, colors, d, pair)
            slots.append(d)
            if d in port_of:
                j = port_of[d]
                break
            d = twin[d]
            slots.append(d)
        assert i < j
        reached.update((i, j))
        paths.append(((i, j), slots))
    return paths


def probe_repair(graph, twin, colors, exterior, word, pair, ranks, rank, budget=None):
    """Stop on a decreasing path or before following the last inferred path."""
    port_of = {d: i for i, d in enumerate(exterior) if word[i] in pair}
    frontiers = {i: [d] for d, i in port_of.items()}
    pending = set(frontiers)
    assert len(pending) >= 4
    completed = []
    favorable = {ends for ends in combinations(frontiers, 2)
                 if any(ranks[canonical(after)] < rank for _, after in
                        switches(word, pair, (ends,)))}
    visits = len(pending)
    while len(pending) > 2:
        for i, slots in frontiers.items():
            if i not in pending:
                continue
            d = next_in_pair(graph, colors, slots[-1], pair)
            slots.append(d)
            visits += 1
            if d in port_of:
                j = port_of[d]
                assert i != j and j in pending
                ends = tuple(sorted((i, j)))
                if ends in favorable:
                    return [slots], visits
                completed.append((ends, slots))
                pending.difference_update(ends)
                if len(pending) == 2:
                    break
            else:
                slots.append(twin[d])
                visits += 1
            if budget is not None and visits >= budget:
                return None, visits

    pairing = tuple(ends for ends, _ in completed) + (tuple(sorted(pending)),)
    selected = next(use for use, after in switches(word, pair, pairing)
                    if not use[-1] and ranks[canonical(after)] < rank)
    return [slots for use, (_, slots) in zip(selected, completed) if use], visits


def adaptive_repair(graph, twin, colors, exterior, word, pairs, ranks, rank):
    """Use doubling budgets to find a fast certified pair deterministically."""
    assert pairs
    budget = 8
    visits = 0
    while True:
        for pair in pairs:
            changed, cost = probe_repair(graph, twin, colors, exterior, word, pair, ranks, rank, budget)
            visits += cost
            if changed is not None:
                return pair, changed, visits
        budget *= 2


def lift(graph, twin, colors, internal, legs, template, *, probe=False, adaptive=False):
    """Reinsert the configuration, reporting the rounds and darts visited."""
    extension, ranks, choices = certificate(template)
    exterior = tuple(b for _, b in legs)
    rounds = 0
    visits = 0
    while True:
        word = tuple(colors[d] for d in exterior)
        normalized = canonical(word)
        rank = ranks[normalized]
        palette = tuple(dict.fromkeys(word)) + tuple(c for c in COLORS if c not in word)
        if rank == 0:
            for (d, e), c in zip(internal, extension[normalized]):
                colors[d] = colors[e] = palette[c - 1]
            for d, e in legs:
                colors[d] = colors[e]
            return rounds, visits
        default = choices[normalized]
        pair = tuple(palette[c - 1] for c in default)
        if adaptive:
            pairs = decreasing_pairs(template, normalized)
            if len(pairs) == 1:
                changed, cost = probe_repair(graph, twin, colors, exterior, word, pair, ranks, rank)
            else:
                actual_pairs = [tuple(palette[c - 1] for c in candidate) for candidate in pairs]
                pair, changed, cost = adaptive_repair(graph, twin, colors, exterior, word,
                                                      actual_pairs, ranks, rank)
        elif probe:
            changed, cost = probe_repair(graph, twin, colors, exterior, word, pair, ranks, rank)
        else:
            paths = exterior_paths(graph, twin, colors, exterior, pair)
            cost = sum(len(slots) for _, slots in paths)
            matching = tuple(endpoints for endpoints, _ in paths)
            assert matching in pairings(tuple(i for i, c in enumerate(word) if c in pair))
            selected = next(use for use, after in switches(word, pair, matching)
                            if ranks[canonical(after)] < rank)
            changed = [slots for use, (_, slots) in zip(selected, paths) if use]
        visits += cost
        for slots in changed:
            for d in slots:
                colors[d] ^= pair[0] ^ pair[1]
        rounds += 1
