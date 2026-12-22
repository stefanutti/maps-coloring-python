"""Verify reducibility of the six-spoke wheel with one degree-five neighbour."""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path


COLORS = range(4)
RING_LENGTH = 11
EXTERIOR_NEIGHBORS = ((10, 0), (0, 1, 2), (2, 3, 4), (4, 5, 6), (6, 7, 8), (8, 9, 10))


def canonical(colors):
    renaming = {}
    return tuple(renaming.setdefault(color, len(renaming)) for color in colors)


def ring_colorings():
    rows = [(0,)]
    for _ in range(1, RING_LENGTH):
        rows = [row + (c,) for row in rows for c in range(min(3, max(row) + 1) + 1) if c != row[-1]]
    return [row for row in rows if row[-1] != row[0]]


def extends(boundary):
    for center in COLORS:
        domains = [
            tuple(c for c in COLORS if c != center and all(c != boundary[p] for p in neighbors))
            for neighbors in EXTERIOR_NEIGHBORS
        ]
        rim = [()]
        for choices in domains:
            rim = [row + (c,) for row in rim for c in choices if not row or c != row[-1]]
        if any(row[0] != row[-1] for row in rim):
            return True
    return False


@lru_cache(maxsize=None)
def component_switches(run_count):
    if run_count == 1:
        return ((0,),)

    # The runs of a color pair and of its complement alternate around the ring.
    parts = [()]
    for _ in range(run_count // 2):
        parts = [part + (j,) for part in parts for j in range(max(part, default=-1) + 2)]

    scenarios = []
    quartets = list(combinations(range(run_count), 4))
    for even in parts:
        for odd in parts:
            group = tuple(label for e, o in zip(even, odd) for label in (2 * e, 2 * o + 1))
            if any(group[a] == group[c] and group[b] == group[d] and group[a] != group[b]
                   for a, b, c, d in quartets):
                continue
            blocks = {}
            for i, label in enumerate(group):
                blocks[label] = blocks.get(label, 0) | 1 << i
            masks = [0]
            for label, block in blocks.items():
                # Flipping all blocks permutes the four color names.
                if label != group[0]:
                    masks.extend([mask | block for mask in masks])
            scenarios.append(tuple(masks))
    return tuple(scenarios)


@lru_cache(maxsize=None)
def switch_results(boundary, partner):
    pair_membership = [c in (0, partner) for c in boundary]
    starts = [i for i in range(RING_LENGTH) if pair_membership[i] != pair_membership[i-1]]
    if not starts:
        return ((boundary,),)
    run_at = [len(starts) - 1] * RING_LENGTH
    for run, i in enumerate(starts):
        end = starts[run + 1] if run + 1 < len(starts) else RING_LENGTH
        run_at[i:end] = [run] * (end - i)

    @lru_cache(maxsize=None)
    def apply(mask):
        # With color names in F_2^2, the complementary swaps have the same XOR difference.
        return canonical(c ^ partner if mask & (1 << run) else c for c, run in zip(boundary, run_at))

    return tuple(tuple({apply(mask) for mask in scenario}) for scenario in component_switches(len(starts)))


def verify_wheel():
    states = ring_colorings()
    ranks = {state: (0, 0) for state in states if extends(state)}
    undecided = [state for state in states if state not in ranks]
    level = 1
    while undecided:
        newly_certified = {}
        for state in undecided:
            for partner in (1, 2, 3):
                if all(any(outcome in ranks for outcome in scenario)
                       for scenario in switch_results(state, partner)):
                    newly_certified[state] = (level, partner)
                    break
        if not newly_certified:
            raise RuntimeError(f'{len(undecided)} boundary colorings have no certificate')
        ranks.update(newly_certified)
        undecided = [state for state in undecided if state not in newly_certified]
        level += 1
    return ranks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ranks', type=Path, help='Write each boundary coloring and its certificate')
    args = parser.parse_args()
    ranks = verify_wheel()
    histogram = Counter(level for level, _ in ranks.values())
    print(f'{len(ranks)} certified boundary colorings')
    print(' '.join(f'{level}={histogram[level]}' for level in sorted(histogram)))
    if args.ranks:
        with args.ranks.open('w') as stream:
            for state, (level, partner) in sorted(ranks.items()):
                word = ''.join(map(str, state))
                print('W6_566666', word, level, partner, file=stream)


if __name__ == '__main__':
    main()
