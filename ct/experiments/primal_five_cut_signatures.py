"""Check the finite signature claims for a primal five-edge cut."""

from itertools import combinations


PORTS = tuple(range(5))
SIGNATURES = tuple(map(frozenset, combinations(PORTS, 2)))


def cap_languages():
    languages = {'P': {frozenset((i, (i + 1) % 5)) for i in PORTS}}
    for i in PORTS:
        a, b, c, d = ((i + offset) % 5 for offset in range(1, 5))
        languages[f'H{i}'] = set(map(frozenset, combinations((b, c, d), 2)))
        languages[f'T{i}'] = {frozenset((left, right))
                              for left in (a, b) for right in (c, d)}
    return languages


def kempe_closed(family):
    for fixed in PORTS:
        cycle = [port for port in PORTS if port != fixed]
        for i, port in enumerate(cycle):
            if frozenset((fixed, port)) in family:
                previous = frozenset((fixed, cycle[i - 1]))
                following = frozenset((fixed, cycle[(i + 1) % 4]))
                if previous not in family and following not in family:
                    return False
    return True


def main():
    caps = cap_languages()
    families = (frozenset(family) for size in range(1, len(SIGNATURES) + 1)
                for family in combinations(SIGNATURES, size))
    closed = [family for family in families if kempe_closed(family)]
    with_side = [family for family in closed if family & caps['P']]
    assert all(any(language <= family for language in caps.values()) for family in with_side)

    disjoint = [(left, right) for left, right in combinations(closed, 2) if not left & right]

    def sufficient(names):
        return all(any(not (left & caps[name] and right & caps[name]) for name in names)
                   for left, right in disjoint)

    assert sufficient(('P', 'H0', 'H1', 'H2'))
    assert not any(sufficient(names) for names in combinations(caps, 3))
    sufficient_fours = sum(sufficient(names) for names in combinations(caps, 4))

    without_pentagon = [(left, right) for left, right in disjoint
                        if all(left & language and right & language
                               for name, language in caps.items() if name != 'P')]
    diagonals = frozenset(SIGNATURES) - caps['P']
    assert len(without_pentagon) == 1
    assert set(without_pentagon[0]) == {frozenset(caps['P']), diagonals}

    print(f'{len(closed)} nonempty Kempe-closed families')
    print(f'{len(with_side)} with a side, each containing an entire cap language')
    print(f'{sufficient_fours} sufficient fixed choices of four caps, none of three')
    print('Without the pentagon, the sides and diagonals are the sole disjoint pair')


if __name__ == '__main__':
    main()
