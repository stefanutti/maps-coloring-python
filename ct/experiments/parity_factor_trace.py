"""Use three symbolic edge states to lift a fixed primal reduction trace."""

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import product
import json
from pathlib import Path

from rooted_theta_ears import PlaneMap, run_reduction


MATCHING = -1
EVEN = 0
ODD = 1


@dataclass
class Fragment:
    children: tuple
    witnesses: dict
    original: tuple = ()


class FactorTrace:
    """Track matching incidence or factor path parity for each current edge."""

    def __init__(self, graph):
        self.graph = graph
        self.at = [-1] * len(graph.twin)
        self.fragments = []
        self.closed = []
        self.conflict = None
        self.steps = 0
        for d, e in enumerate(graph.twin):
            if d < e:
                self.insert(d, e, Fragment((), {MATCHING: (), ODD: ()}, (d, e)))

    def insert(self, d, e, fragment):
        assert not {EVEN, ODD} <= fragment.witnesses.keys()
        assert not {MATCHING, EVEN} <= fragment.witnesses.keys()
        self.at[d] = self.at[e] = len(self.fragments)
        self.fragments.append(fragment)

    def join_path(self, children):
        left, right = (self.fragments[node].witnesses for node in children)
        witnesses = {}
        for a, b in product(left, right):
            if MATCHING not in (a, b):
                witnesses.setdefault(a ^ b, (a, b))
        return Fragment(children, witnesses)

    def join_digon(self, children):
        # Child order is left exterior, right exterior, then the two parallels.
        options = [self.fragments[node].witnesses for node in children]
        witnesses = {}
        for a, b, p, q in product(*options):
            if a == b == MATCHING:
                if p == q and p != MATCHING:
                    witnesses.setdefault(MATCHING, (a, b, p, q))
            elif MATCHING not in (a, b) and (p == MATCHING) != (q == MATCHING):
                path = q if p == MATCHING else p
                witnesses.setdefault(a ^ b ^ path, (a, b, p, q))
        return Fragment(children, witnesses)

    def on_step(self, deleted, opposite, joins):
        if self.conflict is not None:
            return
        self.steps += 1
        first, second = joins
        left, a, right, b = second
        inner = next((d for d in first[::2] if d in (a, b)), None)
        removed = self.at[deleted]

        if inner is None:
            replacements = [(u, v, self.join_path((self.at[u], self.at[v])))
                            for u, _, v, _ in joins]
            if MATCHING not in self.fragments[removed].witnesses:
                self.conflict = 'removed_fragment_has_no_matching_state'
            elif any(not fragment.witnesses for _, _, fragment in replacements):
                self.conflict = 'join_has_no_factor_path'
            else:
                self.closed.append((removed, MATCHING))
        else:
            outer_first = first[2] if first[0] == inner else first[0]
            outer_second = right if a == inner else left
            children = (self.at[outer_first], self.at[outer_second], self.at[inner], removed)
            fragment = self.join_digon(children)
            replacements = [(left, right, fragment)]
            if not fragment.witnesses:
                self.conflict = 'digon_has_no_state'

        if self.conflict is None:
            self.at[deleted] = self.at[opposite] = -1
            for _, u, _, v in joins:
                self.at[u] = self.at[v] = -1
            for u, v, fragment in replacements:
                self.insert(u, v, fragment)

    def finish(self):
        if self.conflict is not None:
            return None
        final = sorted({node for node in self.at if node >= 0})
        assert len(final) == 3
        options = [self.fragments[node].witnesses for node in final]
        for states in product(*options):
            if states.count(MATCHING) == 1 and sum(s for s in states if s != MATCHING) % 2 == 0:
                return self.expand(self.closed + list(zip(final, states)))
        self.conflict = 'theta_has_no_compatible_state'
        return None

    def expand(self, roots):
        colors = [0] * len(self.at)
        seen = bytearray(len(self.fragments))
        stack = list(roots)
        while stack:
            node, state = stack.pop()
            assert not seen[node]
            seen[node] = 1
            fragment = self.fragments[node]
            if fragment.original:
                if state == MATCHING:
                    d, e = fragment.original
                    colors[d] = colors[e] = 3
            else:
                stack.extend(zip(fragment.children, fragment.witnesses[state]))
        assert all(seen)

        graph = self.graph
        for start, color in enumerate(colors):
            if color == 0:
                d = start
                color = 1
                while True:
                    e = graph.twin[d]
                    assert colors[d] == colors[e] == 0
                    colors[d] = colors[e] = color
                    d = next(slot for slot in graph.darts[graph.origin[e]]
                             if slot != e and colors[slot] != 3)
                    color = 3 - color
                    if d == start:
                        assert color == 1
                        break
        assert all(sorted(colors[d] for d in incident) == [1, 2, 3] for incident in graph.darts)
        return colors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--first', type=int, default=1)
    parser.add_argument('--last', type=int)
    parser.add_argument('--edge', type=int, nargs=2)
    args = parser.parse_args()
    if args.first < 1 or (args.last is not None and args.last < args.first):
        parser.error('Invalid line range')
    counts = Counter()
    with args.input.open() as stream:
        for number, line in enumerate(stream, 1):
            if args.last is not None and number > args.last:
                break
            if number < args.first:
                continue
            graph = PlaneMap([[edge[:2] for edge in face] for face in json.loads(line)])
            anchor = graph.choose_edge(args.edge)
            factor = FactorTrace(graph)
            result = run_reduction(graph, anchor, graph.facial_cycles(anchor), 0, on_step=factor.on_step)
            colors = factor.finish()
            status = 'colored' if colors is not None else factor.conflict
            counts[status] += 1
            print(json.dumps({'map': number, 'result': status, 'states_through_step': factor.steps,
                              'trace_steps': result['steps']}), flush=True)
    print(json.dumps({'totals': dict(counts)}))


if __name__ == '__main__':
    main()
