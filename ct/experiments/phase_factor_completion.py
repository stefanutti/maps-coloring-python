"""Test joint phases of disjoint matching switches using only primal paths."""

import argparse
from collections import Counter, deque
from dataclasses import dataclass
from itertools import product
import json
from pathlib import Path

from factor_guided_trace import Factor, apply_flip, blind_matching, build_trace, flip_candidates, improve
from rooted_theta_ears import PlaneMap, original_colors


@dataclass
class Completion:
    phases: list
    counts: Counter


@dataclass
class PhaseState:
    ports: list
    pair: tuple
    wire: list
    bit: list


class ParityComponents:
    """Connectivity with component parity and temporary unions."""

    def __init__(self, bits):
        self.parent = list(range(len(bits)))
        self.size = [1] * len(bits)
        self.bit = bits
        self.odd = sum(bits)
        self.history = []

    def root(self, u):
        while u != self.parent[u]:
            u = self.parent[u]
        return u

    def add(self, edges):
        for u, v in edges:
            a, b = self.root(u), self.root(v)
            if a == b:
                continue
            if self.size[a] < self.size[b]:
                a, b = b, a
            self.history.append(b)
            self.parent[b] = a
            self.size[a] += self.size[b]
            self.odd -= 2 * self.bit[a] * self.bit[b]
            self.bit[a] ^= self.bit[b]

    def restore(self, checkpoint):
        while len(self.history) > checkpoint:
            b = self.history.pop()
            a = self.parent[b]
            self.parent[b] = b
            self.size[a] -= self.size[b]
            self.bit[a] ^= self.bit[b]
            self.odd += 2 * self.bit[a] * self.bit[b]


class PhaseNetwork:
    """Pair ports by fixed factor paths and switch between two pairings per ring."""

    def __init__(self, factor, rings, parity=None):
        graph = factor.graph
        self.parity = parity if parity is not None else [1] * len(graph.twin)
        vertices = len(graph.labels)
        self.owner = [-1] * vertices
        self.ports = []
        self.pair = ([-1] * vertices, [-1] * vertices)
        self.wire = [-1] * vertices
        self.bit = [0] * vertices
        on_switch = bytearray(len(graph.twin))
        touched = set()
        for i, ring in enumerate(rings):
            ports = [graph.origin[d] for d in ring]
            assert len(ports) >= 4 and len(set(ports)) == len(ports)
            assert all(self.owner[u] < 0 for u in ports)
            self.ports.append(ports)
            for u, v, d in zip(ports, ports[1:] + ports[:1], ring):
                assert v == graph.origin[graph.twin[d]] and self.parity[d] == 1
                self.owner[u] = i
                on_switch[d] = on_switch[graph.twin[d]] = 1
                pair = self.pair[factor.matching[d]]
                assert pair[u] == pair[v] == -1
                pair[u], pair[v] = v, u
                touched.add(factor.owner[u])
        self.fixed_odd = sum(sum(self.parity[d] for d in cycle) % 2
                             for i, cycle in enumerate(factor.cycles) if i not in touched)
        for ports in self.ports:
            for u in ports:
                if self.wire[u] >= 0:
                    continue
                d = next(d for d in graph.darts[u]
                         if not factor.matching[d] and not on_switch[d])
                bit = 1  # One selected factor side of a switch per wire traversal.
                while True:
                    bit ^= self.parity[d]
                    arrival = graph.twin[d]
                    v = graph.origin[arrival]
                    if self.owner[v] >= 0:
                        break
                    d = next(d for d in graph.darts[v] if d != arrival and not factor.matching[d])
                assert self.wire[v] == -1
                self.wire[u], self.wire[v] = v, u
                self.bit[u] = self.bit[v] = bit

    def components(self, ports, wire, roots):
        seen = set()
        for root in roots:
            if root in seen or not ports[root]:
                continue
            seen.add(root)
            group = [root]
            for i in group:
                for u in ports[i]:
                    j = self.owner[wire[u]]
                    if j not in seen:
                        seen.add(j)
                        group.append(j)
            yield group

    def circuits(self, group, phases, state):
        cycle_of = {}
        parities = []
        for i in group:
            for start in state.ports[i]:
                if start in cycle_of:
                    continue
                u = start
                parity = 0
                while True:
                    v = state.wire[u]
                    cycle_of[u] = cycle_of[v] = len(parities)
                    parity ^= state.bit[u]
                    u = state.pair[phases[self.owner[v]]][v]
                    if u == start:
                        break
                parities.append(parity)
        return cycle_of, parities

    def charge_is_balanced(self, group, state):
        values = {}
        for root in group:
            if root in values:
                continue
            values[root] = 0
            queue = [root]
            for i in queue:
                for u in state.ports[i]:
                    j = self.owner[state.wire[u]]
                    value = values[i] ^ state.bit[u]
                    if j in values:
                        if values[j] != value:
                            return False
                    else:
                        values[j] = value
                        queue.append(j)
        return True

    def two_port_phase(self, i, phases, state):
        ports, wire, bit = state.ports[i], state.wire, state.bit
        exits = [u for u in ports if self.owner[wire[u]] != i]
        assert len(exits) in (0, 2)
        if exits:
            a, b = exits
            previous = wire[a], wire[b], bit[a], bit[b]
            local = sum(bit[u] for u in ports if self.owner[wire[u]] == i and u < wire[u]) % 2
            wire[a], wire[b], bit[a], bit[b] = b, a, local, local
        choice = None
        for phase in (0, 1):
            phases[i] = phase
            if not any(self.circuits([i], phases, state)[1]):
                choice = phase
                break
        if exits:
            wire[a], wire[b], bit[a], bit[b] = previous
        return choice

    def simplify(self, group, fixed, phases, state, counts):
        ports, pair, wire, bit = state.ports, state.pair, state.wire, state.bit
        external = {i: sum(self.owner[wire[u]] != i for u in ports[i]) for i in group}
        forced = {i: fixed[i] for i in group if i in fixed}
        pending = deque(i for i in group if i in forced or external[i] <= 2)
        loops = deque(u for i in group for u in ports[i] if self.owner[wire[u]] == i)
        while pending or loops:
            if not pending:
                u = loops.popleft()
                i = self.owner[u]
                if u not in ports[i]:
                    continue
                v = wire[u]
                if pair[0][u] == v:
                    same = 0
                elif pair[1][u] == v:
                    same = 1
                else:
                    continue
                if bit[u]:
                    forced[i] = 1 - same
                    pending.append(i)
                    counts['forced_by_odd_loop'] += 1
                else:
                    a, b = pair[1 - same][u], pair[1 - same][v]
                    pair[1 - same][a], pair[1 - same][b] = b, a
                    del ports[i][u], ports[i][v]
                    loops.extend((a, b))
                    counts['neutral_loops_removed'] += 1
                    if len(ports[i]) == 2:
                        pending.append(i)
                continue

            i = pending.popleft()
            if not ports[i]:
                continue
            if i in forced:
                phase = forced[i]
            elif len(ports[i]) == 2:
                phase = 0
            else:
                phase = self.two_port_phase(i, phases, state)
                if phase is None:
                    return False
            phases[i] = phase
            for u in ports[i]:
                v = pair[phase][u]
                if u > v:
                    continue
                a, b = wire[u], wire[v]
                if a == v:
                    if bit[u]:
                        return False
                else:
                    wire[a], wire[b] = b, a
                    bit[a] = bit[b] = bit[u] ^ bit[v]
                    j = self.owner[a]
                    if j != i and j == self.owner[b]:
                        external[j] -= 2
                        loops.extend((a, b))
                        if external[j] <= 2:
                            pending.append(j)
            ports[i].clear()
            counts['eliminated_switches'] += 1
        return True

    def switch_square_forest(self, group, free_squares, phases, state):
        cycle_of, parities = self.circuits(group, phases, state)
        adjacency = [[] for _ in parities]
        for i in free_squares:
            # The two phase-zero pairs are the two branches of this switch.
            a = next(iter(state.ports[i]))
            b = next(u for u in state.ports[i] if u not in (a, state.pair[0][a]))
            x, y = cycle_of[a], cycle_of[b]
            if x != y:
                adjacency[x].append((y, i))
                adjacency[y].append((x, i))
        seen = bytearray(len(adjacency))
        selected = []
        odd = 0
        for root in range(len(adjacency)):
            if seen[root]:
                continue
            seen[root] = 1
            cluster = [root]
            for x in cluster:
                for y, i in adjacency[x]:
                    if not seen[y]:
                        seen[y] = 1
                        cluster.append(y)
                        selected.append(i)
            odd += sum(parities[x] for x in cluster) % 2
        return selected, odd

    def best_single_long(self, group, squares, long, state):
        """Find the best phase-zero state or one long flip, with free square phases."""
        ports = [u for i in group for u in state.ports[i]]
        slot = {u: n for n, u in enumerate(ports)}
        bits = [0] * len(ports)
        always = []
        for u in ports:
            v = state.wire[u]
            if u < v:
                bits[slot[u]] = state.bit[u]
                always.append((slot[u], slot[v]))
        for i in squares:
            a = next(iter(state.ports[i]))
            always.extend((slot[a], slot[u]) for u in state.ports[i] if u != a)
        pairs = tuple([[(slot[u], slot[rule[u]]) for u in state.ports[i] if u < rule[u]]
                       for i in long] for rule in state.pair)

        conn = ParityComponents(bits)
        conn.add(always)
        permanent = len(conn.history)
        for first in pairs[0]:
            conn.add(first)
        best, choice = conn.odd, None
        conn.restore(permanent)

        def visit(left, right):
            nonlocal best, choice
            if not best:
                return
            if right - left == 1:
                checkpoint = len(conn.history)
                conn.add(pairs[1][left])
                if conn.odd < best:
                    best, choice = conn.odd, long[left]
                conn.restore(checkpoint)
            else:
                middle = (left + right) // 2
                checkpoint = len(conn.history)
                for i in range(middle, right):
                    conn.add(pairs[0][i])
                visit(left, middle)
                conn.restore(checkpoint)
                for i in range(left, middle):
                    conn.add(pairs[0][i])
                visit(middle, right)
                conn.restore(checkpoint)

        if long and best:
            visit(0, len(long))
        return choice, best

    def solve(self, long_bound, fixed=None, one_long_sweep=False):
        """Find a phase for each soluble component and report exact rejections."""
        fixed = {} if fixed is None else fixed
        assert all(0 <= i < len(self.ports) and p in (0, 1) for i, p in fixed.items())
        phases = [0] * len(self.ports)
        counts = Counter(fixed_odd=self.fixed_odd)
        state = PhaseState([dict.fromkeys(ports) for ports in self.ports],
                           (self.pair[0][:], self.pair[1][:]), self.wire[:], self.bit[:])
        for group in self.components(self.ports, self.wire, range(len(self.ports))):
            trial = {i: fixed.get(i, 0) for i in group}
            if not self.simplify(group, fixed, trial, state, counts):
                counts['rejected'] += 1
                continue
            outcome = 'solved'
            partial = True
            for residual in self.components(state.ports, state.wire, group):
                if self.charge_is_balanced(residual, state):
                    continue
                squares = [i for i in residual if len(state.ports[i]) == 4]
                long = [i for i in residual if len(state.ports[i]) != 4]
                if len(long) > long_bound:
                    if not one_long_sweep:
                        outcome, partial = 'unresolved', False
                        continue
                    choice, odd = self.best_single_long(residual, squares, long, state)
                    if choice is not None:
                        trial[choice] = 1
                    tree, verified = self.switch_square_forest(residual, squares, trial, state)
                    assert odd == verified
                    for i in tree:
                        trial[i] = 1
                    counts['single_long_sweeps'] += 1
                    if odd:
                        outcome = 'unresolved'
                    continue
                for values in product((0, 1), repeat=len(long)):
                    trial.update(zip(long, values))
                    tree, odd = self.switch_square_forest(residual, squares, trial, state)
                    if not odd:
                        for i in tree:
                            trial[i] = 1
                        break
                else:
                    outcome = 'rejected'
                    break
            if outcome == 'unresolved' and partial:
                unchanged = PhaseState(self.ports, self.pair, self.wire, self.bit)
                before = sum(self.circuits(group, phases, unchanged)[1])
                after = sum(self.circuits(group, trial, unchanged)[1])
                if after < before:
                    for i, phase in trial.items():
                        phases[i] = phase
                    counts['odd_removed_without_completion'] += before - after
            if outcome == 'solved':
                for i, phase in trial.items():
                    phases[i] = phase
            counts[outcome] += 1
        return Completion(phases, counts)


def choose_disjoint_family(factor):
    rings = []
    taken = set()
    odd = {i for i, ring in enumerate(factor.cycles) if len(ring) % 2}
    ranked = [[], [], []]
    for candidate in flip_candidates(factor, True):
        if len(candidate.ring) >= 4:
            count = sum(i in odd for i in candidate.owners)
            ranked[min(2, count)].append(candidate.ring)
    for partition in reversed(ranked):
        for ring in partition:
            vertices = {factor.graph.origin[d] for d in ring}
            if taken.isdisjoint(vertices):
                taken.update(vertices)
                rings.append(ring)
    return rings


def difference_family(graph, matching, other):
    """Read the disjoint alternating cycles of the symmetric difference."""
    seen = bytearray(len(graph.twin))
    rings = []
    for start in range(len(graph.twin)):
        if seen[start] or matching[start] == other[start]:
            continue
        ring = []
        d = start
        while True:
            e = graph.twin[d]
            seen[d] = seen[e] = 1
            ring.append(d)
            d = next(slot for slot in graph.darts[graph.origin[e]]
                     if slot != e and matching[slot] != other[slot])
            if d == start:
                break
        # A parallel pair changes edge identity but has the same factor parity.
        if len(ring) > 2:
            rings.append(ring)
    return rings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--first', type=int, default=1)
    parser.add_argument('--last', type=int)
    parser.add_argument('--long-bound', type=int, default=4)
    parser.add_argument('--prepare-rounds', type=int, default=0)
    parser.add_argument('--phase-rounds', type=int, default=1)
    parser.add_argument('--one-long-sweep', action='store_true')
    parser.add_argument('--second-matching', action='store_true',
                        help='Use the difference with a least-overlap ordinary matching')
    parser.add_argument('--perturb-oracle', action='store_true',
                        help='Start by toggling all chosen switches of an oracle matching')
    args = parser.parse_args()
    if (args.first < 1 or (args.last is not None and args.last < args.first)
            or not 0 <= args.long_bound <= 10 or args.prepare_rounds < 0 or args.phase_rounds < 1):
        parser.error('Invalid line range or bound')
    if args.perturb_oracle and (args.prepare_rounds or args.second_matching):
        parser.error('Oracle controls keep the switch family chosen before perturbing')
    with args.input.open() as stream:
        for number, line in enumerate(stream, 1):
            if args.last is not None and number > args.last:
                break
            if number < args.first:
                continue
            raw = json.loads(line)
            graph = PlaneMap([[edge[:2] for edge in face] for face in raw])
            family_stats = {}
            if args.perturb_oracle:
                colors, palette = original_colors(graph, raw)
                matching = bytearray(c == palette[0] for c in colors)
                family = choose_disjoint_family(Factor(graph, matching))
                for ring in family:
                    apply_flip(graph, matching, ring)
                factor = Factor(graph, matching)
                initial = factor.odd
            else:
                factor = Factor(graph, blind_matching(graph))
                initial = factor.odd
                factor, _ = improve(factor, args.prepare_rounds, True, True)
                if args.second_matching:
                    other = blind_matching(graph, avoid=factor.matching)
                    family = difference_family(graph, factor.matching, other)
                    family_stats['shared_matching_edges'] = sum(a and b for a, b in
                                                               zip(factor.matching, other)) // 2
                else:
                    family = choose_disjoint_family(factor)
            prepared = factor.odd
            applied = 0
            for attempt in range(1, args.phase_rounds + 1):
                before = factor.odd
                network = PhaseNetwork(factor, family)
                result = network.solve(args.long_bound, one_long_sweep=args.one_long_sweep)
                if args.perturb_oracle:
                    assert not any(result.counts[key] for key in ('fixed_odd', 'rejected'))
                for ring, phase in zip(family, result.phases):
                    if phase:
                        apply_flip(graph, factor.matching, ring)
                        applied += 1
                factor = Factor(graph, factor.matching)
                assert factor.odd <= before
                if not any(result.counts[key] for key in ('fixed_odd', 'rejected', 'unresolved')):
                    assert factor.odd == 0
                if not factor.odd or factor.odd == before:
                    break
            trace = build_trace(factor, 0, 0)
            print(json.dumps({'map': number, 'initial_odd': initial, 'before_phases': prepared,
                              'after_phases': factor.odd, 'switches': len(family),
                              'switches_applied': applied, 'phase_rounds': attempt,
                              **family_stats, **result.counts, **trace}),
                  flush=True)


if __name__ == '__main__':
    main()
