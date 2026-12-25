"""Find a Kempe exit at a five-terminal patch using primal edge slots."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from rooted_theta_ears import PlaneMap, original_colors


COLORS = (1, 2, 3)


def terminal(index):
    """Translate between a terminal index and its negative slot number."""
    return -2 - index


def adjacent(a, b):
    return (a - b) % 5 in (1, 4)


class Exterior:
    """The properly colored exterior of a pentagon added across one face."""

    def __init__(self, graph, colors, removed, ports):
        self.graph = graph
        self.colors = colors[:]
        self.twin = graph.twin[:]
        self.ports = ports
        for u in removed:
            for d in graph.darts[u]:
                self.twin[d] = -1
        for i, d in enumerate(ports):
            self.twin[d] = terminal(i)

    @classmethod
    def from_window(cls, graph, colors, window):
        first, second, third, fourth = window
        removed = [graph.origin[d] for d in (second, third, fourth)]
        ports = [first]
        for before, after in zip(window, window[1:]):
            u = graph.origin[after]
            entering = graph.twin[before]
            outward = next(d for d in graph.darts[u] if d not in (entering, after))
            ports.append(graph.twin[outward])
        ports.append(graph.twin[fourth])
        if any(graph.origin[d] in removed for d in ports):
            return None
        assert len(set(ports)) == 5
        return cls(graph, colors, removed, ports)

    def terminal_colors(self):
        return [self.colors[d] for d in self.ports]

    def follow(self, start, excluded):
        opposite = self.twin[start]
        assert opposite != -1 and self.colors[start] != excluded
        if opposite < 0:
            route = [(opposite, start)]
            current = start
        else:
            route = [(start, opposite)]
            current = opposite
        while current >= 0:
            d = next(d for d in self.graph.darts[self.graph.origin[current]]
                     if d != current and self.colors[d] != excluded)
            if d == start and opposite >= 0:
                break
            current = self.twin[d]
            route.append((d, current))
        return route

    def components(self, excluded):
        seen = bytearray(len(self.twin))
        paths = []
        cycles = []
        for d in self.ports:
            if self.colors[d] != excluded and not seen[d]:
                route = self.follow(d, excluded)
                seen[route[0][1]] = seen[route[-1][0]] = 1
                paths.append(route)
        # Mark the interiors of the terminal paths before collecting cycles.
        for route in paths:
            for u, v in route[1:-1]:
                seen[u] = seen[v] = 1
        for d, e in enumerate(self.twin):
            if e >= 0 and not seen[d] and self.colors[d] != excluded:
                route = self.follow(d, excluded)
                for u, v in route:
                    seen[u] = seen[v] = 1
                cycles.append(route)
        return paths, cycles

    def swap(self, route, excluded):
        for edge in route:
            for d in edge:
                if d >= 0:
                    self.colors[d] = 6 - excluded - self.colors[d]

    def verify_closure(self):
        values = self.terminal_colors()
        prefix = [0]
        for color in values:
            prefix.append(prefix[-1] ^ color)
        assert prefix[-1] == 0
        initial = next(c for c in range(4) if c not in prefix)
        ring = [initial ^ c for c in prefix[:-1]]
        for a, b, color in zip(ring, ring[1:] + ring[:1], values):
            assert {a, b, color} == set(COLORS)
        for incident in self.graph.darts:
            if self.twin[incident[0]] != -1:
                assert {self.colors[d] for d in incident} == set(COLORS)
                assert all(self.twin[d] < 0 or self.colors[d] == self.colors[self.twin[d]]
                           for d in incident)
        return ring


def signature(exterior):
    colors = exterior.terminal_colors()
    counts = Counter(colors)
    assert sorted(counts.values()) == [1, 1, 3]
    return [i for i, c in enumerate(colors) if counts[c] == 1]


def boundary_moves(exterior):
    """Trace the two paths that can move one singleton while fixing the other."""
    i, j = signature(exterior)
    values = exterior.terminal_colors()
    moves = []
    for start, fixed in ((i, j), (j, i)):
        excluded = values[fixed]
        route = exterior.follow(exterior.ports[start], excluded)
        end = terminal(route[-1][1])
        moves.append((adjacent(end, fixed), start, fixed, excluded, route))
    return moves


def cuts_by_switch_cycle(exterior, components, owner, shared, cycle_count):
    """Record each cycle's cuts in the order they occur on each probe component."""
    cuts_by_cycle = [[] for _ in range(cycle_count)]
    for route in components:
        cuts = defaultdict(list)
        for a, b in route:
            if a >= 0 and b >= 0 and exterior.colors[a] == shared:
                cycle = owner[exterior.graph.origin[a]]
                if cycle >= 0:
                    cuts[cycle].append((a, b))
        for cycle, removed in cuts.items():
            cuts_by_cycle[cycle].append((route[0][0], route[-1][1], removed))
    return cuts_by_cycle


def mate_after_switch(exterior, route, cuts, start, shared):
    """Follow just the compressed segments affected by one proposed switch."""
    segments = {}
    for left, right, removed in cuts:
        for (_, end), (begin, _) in zip(removed, removed[1:]):
            segments[end], segments[begin] = begin, end
        first, last = removed[0][0], removed[-1][1]
        if left < 0:
            assert right < 0
            segments[left], segments[first] = first, left
            segments[last], segments[right] = right, last
        else:
            segments[last], segments[first] = first, last
    if start not in segments:
        return None

    new_edges = {}
    for a, b in route:
        if exterior.colors[a] != shared:
            u, v = (next(d for d in exterior.graph.darts[exterior.graph.origin[e]]
                         if exterior.colors[d] == shared) for e in (a, b))
            new_edges[u], new_edges[v] = v, u
    assert len(new_edges) + sum(d < 0 for d in segments) == len(segments)
    current = segments[start]
    while current >= 0:
        current = segments[new_edges[current]]
    return terminal(current)


def switch_predictions(exterior, moves):
    """Yield the new terminal mates after each candidate internal swap."""
    factors = {excluded: exterior.components(excluded) for excluded in COLORS}
    for switch_excluded in COLORS:
        cycles = factors[switch_excluded][1]
        owner = [-1] * len(exterior.graph.labels)
        for cycle, route in enumerate(cycles):
            for a, _ in route:
                owner[exterior.graph.origin[a]] = cycle
        for _, start, fixed, probe_excluded, original in moves:
            if probe_excluded == switch_excluded:
                continue
            shared = 6 - probe_excluded - switch_excluded
            paths, loops = factors[probe_excluded]
            buckets = cuts_by_switch_cycle(exterior, paths + loops, owner, shared, len(cycles))
            for route, cuts in zip(cycles, buckets):
                mate = mate_after_switch(exterior, route, cuts, terminal(start), shared)
                if mate is None:
                    mate = terminal(original[-1][1])
                yield switch_excluded, route, start, fixed, probe_excluded, mate


def verify_predictions(exterior, moves):
    checked = 0
    for excluded, cycle, start, _, probe_excluded, mate in switch_predictions(exterior, moves):
        exterior.swap(cycle, excluded)
        path = exterior.follow(exterior.ports[start], probe_excluded)
        assert terminal(path[-1][1]) == mate
        exterior.swap(cycle, excluded)
        checked += 1
    return checked


def repair(exterior, rotations, cross_check):
    checked = 0
    initial = exterior.terminal_colors()
    for turn in range(rotations + 1):
        i, j = signature(exterior)
        if adjacent(i, j):
            return {'result': 'already_adjacent', 'initial': initial, 'final': initial,
                    'pentagon': exterior.verify_closure(), 'rotations': turn, 'verified': checked}
        moves = boundary_moves(exterior)
        for success, _, _, excluded, route in moves:
            if success:
                exterior.swap(route, excluded)
                return {'result': 'boundary_path', 'initial': initial,
                        'final': exterior.terminal_colors(), 'pentagon': exterior.verify_closure(),
                        'rotations': turn, 'verified': checked, 'path_edges': len(route)}
        if cross_check:
            checked += verify_predictions(exterior, moves)
        for excluded, cycle, start, fixed, probe_excluded, mate in switch_predictions(exterior, moves):
            if not adjacent(mate, fixed):
                continue
            before = exterior.terminal_colors()
            exterior.swap(cycle, excluded)
            assert exterior.terminal_colors() == before
            path = exterior.follow(exterior.ports[start], probe_excluded)
            assert terminal(path[-1][1]) == mate
            exterior.swap(path, probe_excluded)
            return {'result': 'internal_cycle', 'initial': initial,
                    'final': exterior.terminal_colors(), 'pentagon': exterior.verify_closure(),
                    'rotations': turn, 'verified': checked, 'path_edges': len(path),
                    'cycle_edges': len(cycle)}
        if turn < rotations:
            # Move the first singleton of the oriented diagonal {i, i+2}.
            start = i if (i + 2) % 5 == j else j
            _, _, fixed, excluded, route = next(move for move in moves if move[1] == start)
            assert terminal(route[-1][1]) == (fixed + 2) % 5
            exterior.swap(route, excluded)
    return {'result': 'no_exit_in_rounds', 'initial': initial,
            'final': exterior.terminal_colors(), 'rotations': rotations, 'verified': checked}


def choose_window(graph, colors, limit):
    """Prefer a diagonal with neither direct exit present in the oracle coloring."""
    fallback = None
    tried = 0
    for face, ring in enumerate(graph.boundaries):
        if len(ring) < 5:
            continue
        wrapped = ring + ring[:3]
        for position in range(len(ring)):
            window = wrapped[position:position + 4]
            exterior = Exterior.from_window(graph, colors, window)
            if exterior is None:
                continue
            tried += 1
            i, j = signature(exterior)
            is_adjacent = adjacent(i, j)
            if fallback is None or (fallback[0] == 'adjacent' and not is_adjacent):
                kind = 'adjacent' if is_adjacent else 'direct'
                fallback = kind, face, position, exterior
            if not is_adjacent and not any(move[0] for move in boundary_moves(exterior)):
                return ('blocked', face, position, exterior), tried
            if tried >= limit:
                return fallback, tried
    return fallback, tried


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--first', type=int, default=1)
    parser.add_argument('--last', type=int)
    parser.add_argument('--windows', type=int, default=40)
    parser.add_argument('--rotations', type=int, default=5)
    parser.add_argument('--check-predictions', action='store_true')
    args = parser.parse_args()
    if (args.first < 1 or (args.last is not None and args.last < args.first)
            or args.windows < 1 or args.rotations < 0):
        parser.error('Invalid line range, window limit or rotation count')
    counts = Counter()
    with args.input.open() as stream:
        for number, line in enumerate(stream, 1):
            if args.last is not None and number > args.last:
                break
            if number < args.first:
                continue
            raw = json.loads(line)
            graph = PlaneMap([[edge[:2] for edge in face] for face in raw])
            names, palette = original_colors(graph, raw)
            numeric = dict(zip(palette, COLORS))
            selected, tried = choose_window(graph, [numeric[c] for c in names], args.windows)
            counts['maps'] += 1
            counts['windows'] += tried
            if selected is None:
                counts['no_window'] += 1
                continue
            kind, face, position, exterior = selected
            result = repair(exterior, args.rotations, args.check_predictions)
            counts[kind] += 1
            counts[result['result']] += 1
            counts['verified_predictions'] += result['verified']
            if result['rotations']:
                counts['rotated'] += 1
            print(json.dumps({'map': number, 'face': face, 'position': position,
                              'selection': kind, 'windows': tried, **result}), flush=True)
    print(json.dumps({'totals': dict(counts)}))


if __name__ == '__main__':
    main()
