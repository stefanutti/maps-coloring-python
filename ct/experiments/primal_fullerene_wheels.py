"""Verify Kempe ranks of cubic-map wheels with pentagonal and hexagonal sectors."""

import argparse
from collections import Counter
from functools import cache
from itertools import product

from birkhoff_primal_patch import COLORS, canonical, pairings


def encode(word):
    return sum(color << (2 * i) for i, color in enumerate(word))


@cache
def boundary_words(size):
    normalized = {}
    for word in product(COLORS, repeat=size):
        if all(word.count(color) % 2 == size % 2 for color in COLORS):
            normalized[encode(word)] = canonical(word)
    expected = (3**size - 3) // 24 if size % 2 else (3**size + 15) // 24
    assert len(set(normalized.values())) == expected
    return normalized


@cache
def flip_masks(endpoints, delta):
    """List the possible nonempty switches for each planar path pairing."""
    result = []
    for matching in pairings(endpoints):
        masks = [0]
        for u, v in matching:
            path = (delta << (2 * u)) | (delta << (2 * v))
            masks.extend([mask ^ path for mask in masks])
        result.append(tuple(masks[1:]))
    return tuple(result)


def direct_words_edges(lengths):
    """Enumerate all proper colorings of the two cycles and their spokes."""
    boundary = sum(lengths)
    center = len(lengths)
    spokes = tuple(sum(lengths[:i]) for i in range(center))
    ports = tuple(i for i in range(boundary) if i not in spokes)
    edges = tuple((i, (i + 1) % boundary) for i in range(boundary))
    edges += tuple((boundary + i, j) for i, j in enumerate(spokes))
    edges += tuple((boundary + i, boundary + (i + 1) % center) for i in range(center))
    used = [set() for _ in range(boundary + center)]
    words = set()

    def visit(i):
        if i == len(edges):
            word = tuple(next(color for color in COLORS if color not in used[p]) for p in ports)
            words.add(canonical(word))
            return
        u, v = edges[i]
        for color in COLORS:
            if color not in used[u] and color not in used[v]:
                used[u].add(color)
                used[v].add(color)
                visit(i + 1)
                used[u].remove(color)
                used[v].remove(color)

    visit(0)
    return words


def direct_words_ring(lengths):
    """Independently enumerate words by fixing the center cycle first."""
    boundary = sum(lengths)
    spokes = tuple(sum(lengths[:i]) for i in range(len(lengths)))
    direct = set()
    for center in product(COLORS, repeat=len(lengths)):
        if center[0] != 1 or any(color == center[i - 1] for i, color in enumerate(center)):
            continue
        prescribed = {p: center[i] ^ center[i - 1] for i, p in enumerate(spokes)}
        word = []

        def walk(i, previous, last):
            if i == boundary:
                if previous == last:
                    direct.add(canonical(word))
            elif i in prescribed:
                if previous != prescribed[i]:
                    walk(i + 1, previous ^ prescribed[i], last)
            else:
                for color in COLORS:
                    if color != previous:
                        word.append(previous ^ color)
                        walk(i + 1, color, last)
                        word.pop()

        for last in COLORS:
            walk(0, last, last)
    return direct


def lists_extend(lengths, word):
    """Test a fixed word by list-coloring the edges of the center cycle."""
    prefix = [0]
    for color in word:
        prefix.append(prefix[-1] ^ color)
    sectors = []
    start = 0
    for length in lengths:
        sectors.append(prefix[start:start + length])
        start += length - 1
    assert start == len(word) and prefix[-1] == 0

    for offset in (0, *COLORS):
        allowed = [set(COLORS) - {offset ^ value for value in sector} for sector in sectors]
        for first in allowed[0]:
            reachable = {first}
            for choices in allowed[1:]:
                reachable = {color for color in choices if reachable - {color}}
            if reachable - {first}:
                return True
    return False


@cache
def wheel_ranks(lengths):
    """Return the fixed point of the rank rule and its omitted-color choices."""
    port_count = sum(lengths) - len(lengths)
    normalized = boundary_words(port_count)
    words = set(normalized.values())
    direct = direct_words_edges(lengths)
    assert direct == direct_words_ring(lengths) and direct <= words
    ranks = dict.fromkeys(direct, 0)
    choices = {}
    level = 0
    while words != ranks.keys():
        added = {}
        for word in words - ranks.keys():
            initial = encode(word)
            for omitted in COLORS:
                endpoints = tuple(i for i, color in enumerate(word) if color != omitted)
                if endpoints and all(
                    any(normalized[initial ^ mask] in ranks for mask in options)
                    for options in flip_masks(endpoints, omitted)
                ):
                    added[word] = omitted
                    break
        if not added:
            break
        level += 1
        ranks.update(dict.fromkeys(added, level))
        choices.update(added)
    return ranks, choices


def certificate(lengths):
    ranks, choices = wheel_ranks(lengths)
    words = set(boundary_words(sum(lengths) - len(lengths)).values())
    assert ranks.keys() == words, (lengths, "Some boundary words have no rank",
                                    len(words - ranks.keys()))
    return ranks, choices


def wheel_representatives(centers=(5, 6), minimum_pentagons=1):
    for center in centers:
        for lengths in product((2, 3), repeat=center):
            rotations = (word[i:] + word[:i] for word in (lengths, lengths[::-1]) for i in range(center))
            if lengths.count(2) >= minimum_pentagons and lengths == min(rotations):
                yield lengths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--large", action="store_true",
                        help="check centers of size 7 and 8 with at least four pentagonal sectors")
    args = parser.parse_args()
    if args.large:
        prototypes = tuple(wheel_representatives((7, 8), minimum_pentagons=4))
        assert Counter(map(len, prototypes)) == {7: 9, 8: 19}
    else:
        prototypes = tuple(wheel_representatives())
        assert len(prototypes) == 19
    print("Center | Faces around center | Boundary words | Rank counts")
    for lengths in prototypes:
        ranks, _ = certificate(lengths)
        if args.large:
            assert all(lists_extend(lengths, word) == (rank == 0) for word, rank in ranks.items())
        counts = Counter(ranks.values())
        faces = ",".join(str(length + 3) for length in lengths)
        by_rank = " ".join(str(counts[i]) for i in range(len(counts)))
        print(f"{len(lengths)} | {faces} | {len(ranks)} | {by_rank}", flush=True)


if __name__ == "__main__":
    main()
