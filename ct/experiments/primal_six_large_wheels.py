"""Verify the full and one-gap wheels used to exclude a six-large-face core."""

from collections import Counter
from functools import cache
from itertools import product

from birkhoff_primal_patch import pairings
from primal_five_pentagons import direct_words_edges, fan
from primal_fullerene_wheels import boundary_words, direct_words_ring, wheel_representatives


@cache
def pair_classes(endpoint_count, parity):
    """Partition assignments into switch orbits for each noncrossing matching."""
    # Fix the first endpoint's bit, since complementing all bits just renames colors.
    assignments = tuple(bits for bits in range(0, 1 << endpoint_count, 2)
                        if bin(bits).count('1') % 2 == parity)
    partitions = []
    for matching in pairings(tuple(range(endpoint_count))):
        classes = [0] * (1 << (len(matching) - 1))
        for index, bits in enumerate(assignments):
            # The last pair's XOR is determined by the parity of all endpoints.
            signature = sum((((bits >> a) ^ (bits >> b)) & 1) << j
                            for j, (a, b) in enumerate(matching[:-1]))
            classes[signature] |= 1 << index
        partitions.append(tuple(classes))
    return assignments, tuple(partitions)


@cache
def word_groups(size):
    """Index words by the positions using the two colors eligible for a switch."""
    normalized = boundary_words(size)
    words = sorted(set(normalized.values()))
    number = {word: i for i, word in enumerate(words)}
    by_code = {code: number[word] for code, word in normalized.items()}
    groups = []
    for occupied in range(1 << size):
        endpoints = tuple(i for i in range(size) if occupied & (1 << i))
        if len(endpoints) < 4 or len(endpoints) % 2:
            continue
        assignments, partitions = pair_classes(len(endpoints), size % 2)
        # Color 3 is fixed outside the endpoints. Assignment bits choose 1 or 2.
        baseline = sum((1 if occupied & (1 << i) else 3) << (2 * i) for i in range(size))
        indices = tuple(by_code[baseline ^ sum(3 << (2 * port) for j, port in enumerate(endpoints)
                                               if bits & (1 << j))] for bits in assignments)
        groups.append((indices, partitions))
    return number, groups


def boundary_ranks(size, direct):
    """Saturate the directly extendible words under the Kempe rank rule."""
    number, groups = word_groups(size)
    ranked = bytearray(len(number))
    for word in direct:
        ranked[number[word]] = 1
    counts = [len(direct)]
    remaining = len(number) - len(direct)
    while remaining:
        added = set()
        for indices, partitions in groups:
            lower = sum(1 << j for j, i in enumerate(indices) if ranked[i])
            if not lower:
                continue
            candidates = ((1 << len(indices)) - 1) ^ lower
            for partition in partitions:
                for orbit in partition:
                    if not lower & orbit:
                        candidates &= ~orbit
                if not candidates:
                    break
            while candidates:
                bit = candidates & -candidates
                added.add(indices[bit.bit_length() - 1])
                candidates ^= bit
        if not added:
            break
        for i in added:
            ranked[i] = len(counts) + 1
        counts.append(len(added))
        remaining -= len(added)
    ranks = {word: ranked[i] - 1 for word, i in number.items() if ranked[i]}
    return ranks, counts, remaining


def cases():
    for center, max_hexagons in ((7, 4), (8, 4), (9, 4), (10, 2)):
        for lengths in wheel_representatives((center,), center - max_hexagons):
            yield lengths, False
    for center, max_hexagons in ((7, 2), (8, 1), (9, 1)):
        for lengths in product((2, 3), repeat=center - 1):
            if lengths.count(3) <= max_hexagons and lengths <= lengths[::-1]:
                yield lengths, True


def main():
    prototypes = tuple(cases())
    assert Counter((len(lengths) + gap, gap) for lengths, gap in prototypes) == {
        (7, False): 13, (8, False): 19, (9, False): 23, (10, False): 7,
        (7, True): 13, (8, True): 5, (9, True): 5,
    }
    print('Sectors | Ports | Rank counts', flush=True)
    for lengths, gap in prototypes:
        if gap:
            last, spokes, ports, edges = fan(lengths)
            center = len(spokes)
            size = len(ports)
            direct = direct_words_edges(last, ports, edges[:center] + spokes + edges[center:-center])
        else:
            size = sum(lengths) - len(lengths)
            direct = direct_words_ring(lengths)
        _, counts, remaining = boundary_ranks(size, direct)
        sectors = ''.join(str(length + 3) for length in lengths) + ('X' if gap else '')
        assert not remaining, (sectors, remaining)
        print(f'{sectors} | {size} | {" ".join(map(str, counts))}', flush=True)


if __name__ == '__main__':
    main()
