"""Peel short paths in the primal and close the remaining components separately."""

import argparse
from collections import Counter, deque
from dataclasses import dataclass
import json
from pathlib import Path

import birkhoff_primal_patch as birkhoff
from compare_primal_starts import LiveFaces, diamond_reduction
from primal_fullerene_replay import Replay, wheel
from rooted_theta_ears import PlaneMap


def short_strips(neighbors, inside):
    alive = bytearray(v not in inside for v in range(len(neighbors)))
    degrees = [sum(alive[w] for w in incident) for incident in neighbors]
    ready = deque(v for v, degree in enumerate(degrees) if alive[v] and degree <= 2)
    trace = []
    while ready:
        start = ready.popleft()
        if not alive[start]:
            continue
        strip = None
        if degrees[start] <= 1:
            strip = (start,)
        else:
            next_vertices = [v for v in neighbors[start] if alive[v]]
            pair = next((v for v in next_vertices if degrees[v] <= 2), None)
            if pair is not None:
                strip = (start, pair)
            else:
                path = next(((u, v) for u in next_vertices for v in neighbors[u]
                             if v != start and alive[v] and degrees[v] <= 2), None)
                if path is not None:
                    strip = (start, *path)
        if strip is not None:
            trace.append(strip)
            for u in strip:
                alive[u] = 0
            for u in strip:
                for v in neighbors[u]:
                    if alive[v]:
                        degrees[v] -= 1
                        if degrees[v] <= 2:
                            ready.append(v)
    return trace, alive


def components(neighbors, alive):
    seen = bytearray(len(alive))
    for root, present in enumerate(alive):
        if present and not seen[root]:
            seen[root] = 1
            reached = [root]
            for u in reached:
                for v in neighbors[u]:
                    if alive[v] and not seen[v]:
                        reached.append(v)
                        seen[v] = 1
            yield reached


def close_component(graph, vertices, alive):
    darts = [d for v in vertices for d in graph.darts[v]]
    ports = {d for d in darts if not alive[graph.origin[graph.twin[d]]]}
    assert len(ports) >= 2
    order = []
    start = min(ports)
    d = start
    while True:
        if d in ports:
            order.append(d)
        d = graph.rotation[d if d in ports else graph.twin[d]]
        if d == start:
            break
    assert set(order) == ports

    first = len(graph.twin)
    count = len(order)
    rotation = {d: graph.rotation[d] for d in darts}
    twin = {d: graph.twin[d] for d in darts}
    origin = {d: graph.origin[d] for d in darts}
    for i, port in enumerate(order):
        radial, previous, following = range(first + 3 * i, first + 3 * i + 3)
        rotation.update({radial: previous, previous: following, following: radial})
        twin[port], twin[radial] = radial, port
        twin[previous] = first + 3 * ((i - 1) % count) + 2
        twin[following] = first + 3 * ((i + 1) % count) + 1
        for d in (radial, previous, following):
            origin[d] = len(graph.darts) + i
            darts.append(d)

    rings = []
    seen = set()
    for d in darts:
        if d not in seen:
            ring = []
            while d not in seen:
                ring.append(d)
                seen.add(d)
                d = rotation[twin[d]]
            assert d == ring[0]
            rings.append(ring)
    closed = PlaneMap([[(origin[d], origin[twin[d]]) for d in ring] for ring in rings])
    return closed, [d for ring in rings for d in ring], count


@dataclass
class Seed:
    name: str
    inside: set
    patch: object = None
    ports: tuple = ()
    lengths: tuple = ()

    def restore(self, replay):
        if self.patch is None:
            return replay.restore_wheel(self.inside, self.ports, self.lengths)
        graph = replay.graph
        patch = self.patch
        rounds, _ = birkhoff.lift(graph, graph.twin, replay.colors, patch.edges,
                                  patch.legs, patch.template, adaptive=True)
        replay.active.update(self.inside)
        return rounds


def seeds(graph):
    try:
        _, inside, ports, lengths = wheel(graph)
    except (ValueError, AssertionError):
        pass
    else:
        yield Seed('wheel', inside, ports=ports, lengths=lengths)
    first = next(LiveFaces(graph).diamonds(hexagons=True), None)
    if first is not None:
        patch = first[1]
        yield Seed('diamond', {graph.origin[d] for pair in patch.edges for d in pair}, patch=patch)


def replay_from_seed(graph, neighbors, seed, trace, alive):
    result = {'seed': seed.name, 'moves': len(trace), 'residue': sum(alive), 'components': []}
    replay = Replay(graph)
    for component in components(neighbors, alive):
        closed, slots, count = close_component(graph, component, alive)
        assert len(closed.darts) < len(graph.darts)
        result['components'].append((len(component), count))
        repair = diamond_reduction(closed, hexagons=True, adaptive=True, include_colors=True)
        if not repair['colored']:
            return dict(result, colored=False)
        for original, color in zip(slots, repair['colors']):
            if original < len(graph.twin):
                replay.colors[original] = replay.colors[graph.twin[original]] = color
        replay.active.update(component)
    changes = sum(replay.restore_strip(strip) for strip in reversed(trace))
    rounds = seed.restore(replay)
    assert len(replay.active) == len(graph.darts)
    replay.verify(replay.active)
    assert all(replay.colors[d] == replay.colors[e] for d, e in enumerate(graph.twin))
    return dict(result, colored=True, strip_switches=changes, seed_rounds=rounds)


def experiment(graph, *, prefer_smaller_residue=False):
    neighbors = [tuple(graph.origin[graph.twin[d]] for d in incident) for incident in graph.darts]
    assert all(len(set(row)) == 3 and not any(a in neighbors[b] for a, b in zip(row, row[1:] + row[:1]))
               for row in neighbors), 'Requires a simple triangle-free map'
    attempts = []
    alternatives = ((seed, *short_strips(neighbors, seed.inside)) for seed in seeds(graph))
    if prefer_smaller_residue:
        alternatives = sorted(alternatives, key=lambda candidate: sum(candidate[2]))
    for seed, trace, alive in alternatives:
        attempts.append(replay_from_seed(graph, neighbors, seed, trace, alive))
        if attempts[-1]['colored']:
            break
    return {'colored': bool(attempts and attempts[-1]['colored']), 'attempts': attempts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--last', type=int)
    parser.add_argument('--prefer-smaller-residue', action='store_true')
    args = parser.parse_args()
    totals = Counter()
    with args.input.open() as stream:
        for number, line in enumerate(stream, 1):
            if args.last is not None and number > args.last:
                break
            graph = PlaneMap([[edge[:2] for edge in face] for face in json.loads(line)])
            result = experiment(graph, prefer_smaller_residue=args.prefer_smaller_residue)
            totals['colored' if result['colored'] else 'blocked'] += 1
            print(json.dumps({'map': number, **result}), flush=True)
    print(json.dumps({'totals': dict(totals)}))


if __name__ == '__main__':
    main()
