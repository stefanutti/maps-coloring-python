"""Choose a primal reduction through the complement of a perfect matching."""

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import json
from pathlib import Path

from parity_factor_trace import FactorTrace
from rooted_theta_ears import PlaneMap, original_colors, remove_edge, verify_replay


class Factor:
    """Keep the original matching slots and the ordered complementary cycles."""

    def __init__(self, graph, matching):
        self.graph = graph
        self.matching = matching
        self.matched = []
        self.owner = [-1] * len(graph.labels)
        self.cycles = []
        self.ports = []
        for incident in graph.darts:
            selected = [d for d in incident if matching[d]]
            assert len(selected) == 1 and matching[graph.twin[selected[0]]]
            self.matched.append(selected[0])

        for u, incident in enumerate(graph.darts):
            if self.owner[u] != -1:
                continue
            start = next(d for d in incident if not matching[d])
            d = start
            ring = []
            ports = []
            while True:
                u = graph.origin[d]
                assert self.owner[u] == -1
                self.owner[u] = len(self.cycles)
                ring.append(d)
                ports.append(self.matched[u])
                arrival = graph.twin[d]
                d = next(slot for slot in graph.darts[graph.origin[arrival]]
                         if slot != arrival and not matching[slot])
                if d == start:
                    break
            self.cycles.append(ring)
            self.ports.append(ports)
        self.odd = sum(len(cycle) % 2 for cycle in self.cycles)

    def quotient_ears(self, root):
        """DFS chains in the contraction of the complementary cycles."""
        origin, twin, owner = self.graph.origin, self.graph.twin, self.owner
        discovered = [-1] * len(self.cycles)
        parent = [-1] * len(self.cycles)
        discovered[root] = 0
        order = [root]
        stack = list(reversed(self.ports[root]))
        while stack:
            d = stack.pop()
            v = owner[origin[twin[d]]]
            if discovered[v] == -1:
                discovered[v] = len(order)
                parent[v] = twin[d]
                order.append(v)
                stack.extend(reversed(self.ports[v]))
        assert len(order) == len(self.cycles)
        marked = bytearray(len(order))
        marked[root] = 1
        ears = []
        for u in order:
            for d in self.ports[u]:
                e = twin[d]
                v = owner[origin[e]]
                if d == parent[u] or e == parent[v] or (discovered[u], d) >= (discovered[v], e):
                    continue
                assert marked[u]
                while not marked[v]:
                    marked[v] = 1
                    assert parent[v] >= 0
                    e = twin[parent[v]]
                    v = owner[origin[e]]
                ears.append((d, e))
        assert all(marked)
        assert len(ears) == len(origin) // 6 - len(order) + 1
        return ears

    def alternating_tracks(self, crossed):
        """Pair the two passages through each matching edge and read the circuits."""
        graph, matching = self.graph, self.matching
        next_track = [-1] * len(matching)
        for d in self.matched:
            e = graph.twin[d]
            if d > e:
                continue
            u, v = graph.rotation[d], graph.rotation[e]
            u2, v2 = graph.rotation[u], graph.rotation[v]
            for a, b in ((u, v), (u2, v2)) if crossed else ((u, v2), (u2, v)):
                next_track[a], next_track[b] = b, a

        seen = bytearray(len(matching))
        kind = 'crossed_track' if crossed else 'parallel_track'
        for start in range(len(matching)):
            if matching[start] or seen[start]:
                continue
            d = start
            ring = []
            matching_edges = set()
            while True:
                arrival = graph.twin[d]
                seen[d] = seen[arrival] = 1
                m = self.matched[graph.origin[arrival]]
                matching_edges.add(min(m, graph.twin[m]))
                ring.extend((d, m))
                d = next_track[arrival]
                if d == start:
                    break
            if 2 * len(matching_edges) == len(ring):
                yield kind, ring


def build_trace(factor, root, check_every):
    """Reverse quotient ears, collapsing factor digons as they become available."""
    graph, owner = factor.graph, factor.owner
    twin = graph.twin[:]
    live = [set(ports) for ports in factor.ports]
    ears = factor.quotient_ears(root)
    parity = FactorTrace(graph)
    history = []
    counts = Counter()

    def apply(d, kind):
        record = remove_edge(graph, twin, d)
        history.append(record)
        parity.on_step(*record)
        counts[kind] += 1
        if check_every and len(history) % check_every == 0:
            graph.verify(twin, len(graph.labels) - 2 * len(history))

    def collapse(nodes):
        for u in nodes:
            if u != root and len(live[u]) == 2:
                p, q = sorted(live[u])
                d = next(d for d in graph.darts[graph.origin[p]] if d != p)
                assert graph.origin[twin[d]] == graph.origin[q]
                apply(d, 'digon')
                live[u].clear()

    collapse(range(len(live)))
    for d, e in reversed(ears[1:]):
        assert twin[d] == e
        u, v = owner[graph.origin[d]], owner[graph.origin[e]]
        live[u].remove(d)
        live[v].remove(e)
        if u == v:
            assert len(live[u]) >= 2
            apply(d, 'chord')
            collapse((u,))
        else:
            assert len(live[u]) >= 2 and len(live[v]) >= 2
            apply(d, 'between_cycles')
            collapse((u, v))

    assert len(history) == len(graph.labels) // 2 - 1
    assert len(live[root]) == 2 and all(u == root or not ports for u, ports in enumerate(live))
    graph.verify(twin, 2)
    verify_replay(graph, twin, history)
    coloring = parity.finish()
    if factor.odd == 0:
        assert coloring is not None
    if coloring is not None:
        counts['matching_edges_changed'] = sum((c == 3) != m for c, m in
                                               zip(coloring, factor.matching)) // 2
    return {'steps': len(history), 'result': 'colored' if coloring is not None else parity.conflict,
            'states_through_step': parity.steps, **counts}


@dataclass
class Flip:
    kind: str
    ring: list
    owners: dict
    delta: int


def flip_candidates(factor, use_tracks):
    graph, matching = factor.graph, factor.matching
    candidates = []
    for ring in graph.boundaries:
        if len(ring) % 2 == 0 and all(matching[a] != matching[b]
                                     for a, b in zip(ring, ring[1:] + ring[:1])):
            candidates.append(('face', ring))
    if use_tracks:
        candidates.extend(factor.alternating_tracks(crossed=False))
        candidates.extend(factor.alternating_tracks(crossed=True))

    member = [[] for _ in matching]
    for i, (_, ring) in enumerate(candidates):
        for d in ring:
            if not matching[d]:
                member[min(d, graph.twin[d])].append(i)
    cuts = [defaultdict(list) for _ in candidates]
    for cycle, ring in enumerate(factor.cycles):
        for i, d in enumerate(ring):
            for candidate in member[min(d, graph.twin[d])]:
                cuts[candidate][cycle].append(i)
    for (kind, ring), groups in zip(candidates, cuts):
        yield Flip(kind, ring, groups, oddness_change(factor, ring, groups))


def oddness_change(factor, ring, groups):
    graph, matching = factor.graph, factor.matching
    segments = {}
    old_odd = 0
    for cycle, cuts in groups.items():
        path = factor.cycles[cycle]
        old_odd += len(path) % 2
        for cut, following in zip(cuts, cuts[1:] + cuts[:1]):
            u = graph.origin[graph.twin[path[cut]]]
            v = graph.origin[path[following]]
            parity = ((following - cut - 1) % len(path)) % 2
            segments[u], segments[v] = (v, parity), (u, parity)
    connections = {}
    for d in ring:
        if matching[d]:
            u, v = graph.origin[d], graph.origin[graph.twin[d]]
            connections[u], connections[v] = v, u

    remaining = set(segments)
    new_odd = 0
    for start in segments:
        if start not in remaining:
            continue
        u = start
        parity = 0
        while True:
            v, bit = segments[u]
            remaining.remove(u)
            remaining.remove(v)
            parity ^= bit ^ 1
            u = connections[v]
            if u == start:
                break
        new_odd += parity
    return new_odd - old_odd


def apply_flip(graph, matching, ring):
    for d in ring:
        matching[d] ^= 1
        matching[graph.twin[d]] ^= 1


def square_forest(factor):
    """Choose disjoint alternating squares and join even groups of factor cycles."""
    graph, owner = factor.graph, factor.owner
    available = [[] for _ in factor.cycles]
    taken = set()
    for d, e in enumerate(graph.twin):
        if d >= e or not factor.matching[d]:
            continue
        u, v = graph.origin[d], graph.origin[e]
        if owner[u] == owner[v] or u in taken or v in taken:
            continue
        for side in graph.darts[v]:
            if side == e:
                continue
            w = graph.origin[graph.twin[side]]
            m = factor.matched[w]
            x = graph.origin[graph.twin[m]]
            if d >= min(m, graph.twin[m]) or w in taken or x in taken:
                continue
            last = next((a for a in graph.darts[x] if a != graph.twin[m]
                         and graph.origin[graph.twin[a]] == u), None)
            if last is not None:
                ring = [d, side, m, last]
                taken.update((u, v, w, x))
                available[owner[u]].append((owner[v], ring))
                available[owner[v]].append((owner[u], ring))
                break

    visited = bytearray(len(available))
    result = []
    improvement = 0
    for root in range(len(available)):
        if visited[root]:
            continue
        visited[root] = 1
        component = [root]
        tree = []
        for u in component:
            for v, ring in available[u]:
                if not visited[v]:
                    visited[v] = 1
                    component.append(v)
                    tree.append(ring)
        odd = sum(len(factor.cycles[u]) % 2 for u in component)
        if odd >= 2:
            result.extend(tree)
            improvement += odd - odd % 2
    return result, improvement


def improve(factor, rounds, use_tracks, use_forest=False):
    """Batch improvements that touch disjoint factor cycles."""
    stats = Counter()
    for _ in range(rounds):
        if not factor.odd:
            break
        used = set()
        selected = []
        for flip in flip_candidates(factor, use_tracks):
            if flip.delta < 0 and used.isdisjoint(flip.owners):
                used.update(flip.owners)
                selected.append(flip)
        if not selected and use_forest:
            rings, drop = square_forest(factor)
            expected = factor.odd - drop
            if rings:
                for ring in rings:
                    apply_flip(factor.graph, factor.matching, ring)
                factor = Factor(factor.graph, factor.matching)
                assert factor.odd == expected
                stats['forest_squares'] += len(rings)
                stats['rounds'] += 1
                continue
        if not selected:
            stats['stalled'] = 1
            break
        expected = factor.odd + sum(flip.delta for flip in selected)
        for flip in selected:
            apply_flip(factor.graph, factor.matching, flip.ring)
            stats[flip.kind] += 1
        factor = Factor(factor.graph, factor.matching)
        assert factor.odd == expected
        stats['rounds'] += 1
    return factor, dict(stats)


def blind_matching(graph, avoid=None):
    # This experiment supplies a matching without reading the oracle colors.
    import networkx as nx

    slots = {}
    for d, e in enumerate(graph.twin):
        if d < e:
            key = tuple(sorted((graph.origin[d], graph.origin[e])))
            if key not in slots or (avoid is not None and avoid[slots[key]] and not avoid[d]):
                slots[key] = d
    plain = nx.Graph()
    if avoid is None:
        plain.add_edges_from(sorted(slots))
    else:
        plain.add_weighted_edges_from((u, v, 1 - avoid[slots[u, v]]) for u, v in sorted(slots))
    edges = nx.max_weight_matching(plain, maxcardinality=True)
    assert 2 * len(edges) == len(graph.labels)
    matching = bytearray(len(graph.twin))
    for edge in edges:
        d = slots[tuple(sorted(edge))]
        matching[d] = matching[graph.twin[d]] = 1
    return matching


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--first', type=int, default=1)
    parser.add_argument('--last', type=int)
    parser.add_argument('--seed', choices=('oracle', 'odd-oracle', 'blind'), default='oracle')
    parser.add_argument('--rounds', type=int, default=0)
    parser.add_argument('--faces-only', action='store_true')
    parser.add_argument('--square-forest', action='store_true')
    parser.add_argument('--check-every', type=int, default=0)
    args = parser.parse_args()
    if (args.first < 1 or (args.last is not None and args.last < args.first)
            or args.rounds < 0 or args.check_every < 0):
        parser.error('Invalid line range or round count')
    totals = Counter()
    with args.input.open() as stream:
        for number, line in enumerate(stream, 1):
            if args.last is not None and number > args.last:
                break
            if number < args.first:
                continue
            raw = json.loads(line)
            graph = PlaneMap([[edge[:2] for edge in face] for face in raw])
            anchor = graph.choose_edge(None)
            if args.seed == 'blind':
                matching = blind_matching(graph)
            else:
                colors, palette = original_colors(graph, raw)
                name = next(c for c in palette if c != colors[anchor])
                matching = bytearray(c == name for c in colors)
            factor = Factor(graph, matching)
            perturbed = False
            if args.seed == 'odd-oracle':
                bad = next((flip for flip in flip_candidates(factor, not args.faces_only)
                            if flip.delta > 0), None)
                if bad is not None:
                    apply_flip(graph, matching, bad.ring)
                    factor = Factor(graph, matching)
                    assert factor.odd == bad.delta
                    perturbed = True
            initial_odd = factor.odd
            factor, changes = improve(factor, args.rounds, not args.faces_only, args.square_forest)
            root = factor.owner[graph.origin[anchor]]
            result = build_trace(factor, root, args.check_every)
            totals['maps'] += 1
            totals['perturbed'] += perturbed
            totals['odd_at_seed'] += initial_odd
            totals['odd_after_improvement'] += factor.odd
            totals['even_after_improvement'] += factor.odd == 0
            totals['colored_from_odd_factor'] += factor.odd > 0 and result['result'] == 'colored'
            totals[result['result']] += 1
            for field in ('chord', 'digon', 'between_cycles'):
                totals[field] += result.get(field, 0)
            print(json.dumps({'map': number, 'perturbed': perturbed, 'initial_odd': initial_odd,
                              'final_odd': factor.odd, 'improvement': changes, **result}), flush=True)
    if not totals['maps']:
        parser.error('No maps in the selected range')
    print(json.dumps({'totals': dict(totals)}))


if __name__ == '__main__':
    main()
