"""Reinsert disjoint certified patches using deterministic primal region switches."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
from itertools import islice, product
import json
from pathlib import Path
from random import Random

from birkhoff_primal_patch import COLORS, canonical, certificate
from compare_primal_starts import LiveFaces, diamond_reduction
from primal_fullerene_replay import Replay, face_edges
from rooted_theta_ears import PlaneMap


@dataclass(frozen=True)
class Hole:
    vertices: frozenset
    legs: tuple
    ranks: dict

    def rank(self, colors):
        return self.ranks[canonical(tuple(colors[d] for d in self.legs))]


def regions(replay, omitted):
    """Label sectors joined within faces and across edges of the omitted color."""
    graph, colors = replay.graph, replay.colors
    component = [-1] * len(graph.twin)
    count = 0
    for seed, label in enumerate(component):
        if label >= 0:
            continue
        pending = [seed]
        component[seed] = count
        for d in pending:
            e = graph.twin[d]
            following = graph.rotation[e]
            if component[following] < 0:
                component[following] = count
                pending.append(following)
            if colors[d] == omitted and component[e] < 0:
                component[e] = count
                pending.append(e)
        count += 1
    return component, count


def switch_regions(replay, omitted, component, bits):
    graph, colors = replay.graph, replay.colors
    for d, e in enumerate(graph.twin):
        if d < e and colors[d] not in (0, omitted) and bits[component[d]] != bits[component[e]]:
            colors[d] ^= omitted
            colors[e] = colors[d]


def improving_bits(hole, colors, twin, omitted, component):
    word = tuple(colors[d] for d in hole.legs)
    rank = hole.ranks[canonical(word)]
    touched = {r for d in hole.legs if colors[d] != omitted
               for r in (component[d], component[twin[d]])}
    ordered = sorted(touched)
    assert len(ordered) <= len(word)
    for toggles in product((False, True), repeat=len(ordered)):
        bits = dict(zip(ordered, toggles))
        after = tuple(colors[d] ^ omitted
                      if colors[d] != omitted and bits[component[d]] != bits[component[twin[d]]]
                      else colors[d] for d in hole.legs)
        if hole.ranks[canonical(after)] < rank:
            return bits
    return None


def choose_bits(preferences, size, max_ports):
    incident = defaultdict(list)
    weights = {}
    for hole, preferred in preferences.items():
        weights[hole] = 1 << (max_ports - len(preferred))
        for region, bit in preferred.items():
            incident[region].append((hole, bit))
    bits = [False] * size
    for region, constraints in incident.items():
        votes = [0, 0]
        for hole, desired in constraints:
            votes[desired] += weights[hole]
        decision = votes[1] > votes[0]
        bits[region] = decision
        for hole, desired in constraints:
            weights[hole] = 2 * weights[hole] if decision == desired else 0
    return bits, [hole for hole, weight in weights.items() if weight]


def improve(replay, holes, live, max_ports):
    before = {i: holes[i].rank(replay.colors) for i in live}
    covered = set()
    best = {}
    proposal = None
    for omitted in COLORS:
        component, count = regions(replay, omitted)
        preferences = {}
        for i in live:
            bits = improving_bits(holes[i], replay.colors, replay.graph.twin, omitted, component)
            if bits is not None:
                preferences[i] = bits
        covered.update(preferences)
        if len(preferences) > len(best):
            best = preferences
            proposal = omitted, component, count
    assert covered == set(live) and proposal is not None
    omitted, component, count = proposal
    bits, survivors = choose_bits(best, count, max_ports)
    assert len(survivors) * 3 * (1 << max_ports) >= len(live)
    switch_regions(replay, omitted, component, bits)
    assert all(holes[i].rank(replay.colors) < before[i] for i in survivors)
    return survivors


def restore(replay, holes):
    max_ports = max(len(hole.legs) for hole in holes)
    max_rank = max(max(hole.ranks.values()) for hole in holes)
    pending = list(range(len(holes)))
    filled = set()
    epochs = rounds = 0
    while pending:
        live = pending
        for step in range(max_rank + 1):
            deferred = []
            for i in live:
                if holes[i].rank(replay.colors) == 0:
                    if not replay.fill(holes[i].vertices):
                        raise AssertionError('A rank-zero hole must extend')
                    filled.add(i)
                else:
                    deferred.append(i)
            live = deferred
            if not live:
                break
            assert step < max_rank
            live = improve(replay, holes, live, max_ports)
            rounds += 1
        next_pending = [i for i in pending if i not in filled]
        assert len(next_pending) < len(pending)
        pending = next_pending
        epochs += 1
    return epochs, rounds


def disjoint_holes(graph):
    used = set()
    holes = []
    for _, patch in LiveFaces(graph).diamonds(hexagons=True):
        vertices = frozenset(graph.origin[d] for pair in patch.edges for d in pair)
        legs = tuple(e for _, e in patch.legs)
        neighborhood = vertices | {graph.origin[d] for d in legs}
        if not neighborhood & used:
            used.update(neighborhood)
            _, ranks, _ = certificate(patch.template)
            holes.append(Hole(vertices, legs, ranks))
    return holes


def close_batch(graph, holes, inside):
    """Replace each disk by a cycle and keep the surviving original dart slots."""
    faces = []
    slots = []
    cap_at = {}
    next_vertex = len(graph.darts)
    for hole in holes:
        ring = list(range(next_vertex, next_vertex + len(hole.legs)))
        cap_at.update(zip(hole.legs, ring))
        next_vertex += len(ring)
        faces.append(face_edges(ring))
        slots.extend([None] * len(ring))
    for boundary in graph.boundaries:
        ring = []
        sources = []
        for d in boundary:
            e = graph.twin[d]
            u, v = graph.origin[d], graph.origin[e]
            if u not in inside or v not in inside or d in cap_at:
                # A cut edge can also be a segment with both endpoints on disks.
                u = cap_at[e] if u in inside else u
                v = cap_at[d] if v in inside else v
                if ring and ring[-1][1] != u:
                    ring.append((ring[-1][1], u))
                    sources.append(None)
                ring.append((u, v))
                sources.append(d)
        if ring:
            if ring[-1][1] != ring[0][0]:
                ring.append((ring[-1][1], ring[0][0]))
                sources.append(None)
            faces.append(ring)
            slots.extend(sources)
    reduced = PlaneMap(faces)
    assert len(reduced.darts) == len(graph.darts) - len(inside) + len(cap_at)
    return reduced, slots


def oracle_exterior(replay, holes, inside, faces, perturbations):
    graph = replay.graph
    palette = dict(zip(('red', 'green', 'blue'), COLORS))
    replay.colors = [palette[edge[2]] for face in faces for edge in face]
    legs = {d for hole in holes for d in hole.legs}
    for d, e in enumerate(graph.twin):
        if graph.origin[d] in inside and graph.origin[e] in inside and d not in legs:
            replay.colors[d] = 0

    random = Random(42)
    for trial in range(perturbations):
        omitted = COLORS[trial % len(COLORS)]
        component, count = regions(replay, omitted)
        bits = [random.getrandbits(1) for _ in range(count)]
        switch_regions(replay, omitted, component, bits)
        replay.verify(replay.active)
        for hole in holes:
            hole.rank(replay.colors)


def audit(faces, perturbations, from_theta):
    graph = PlaneMap([[edge[:2] for edge in face] for face in faces])
    holes = disjoint_holes(graph)
    assert holes
    replay = Replay(graph)
    inside = {v for hole in holes for v in hole.vertices}
    replay.active = set(range(len(graph.darts))) - inside
    reduced_vertices = 0
    if from_theta:
        reduced, slots = close_batch(graph, holes, inside)
        result = diamond_reduction(reduced, hexagons=True, adaptive=True, include_colors=True)
        assert result['colored'], ('Reduced map did not reach Theta', result['core_faces'])
        reduced_vertices = len(reduced.darts)
        for d, color in zip(slots, result['colors']):
            if d is not None:
                replay.colors[d] = color
        replay.verify(replay.active)
    else:
        oracle_exterior(replay, holes, inside, faces, perturbations)
    positive = sum(hole.rank(replay.colors) > 0 for hole in holes)
    epochs, rounds = restore(replay, holes)
    assert len(replay.active) == len(graph.darts)
    replay.verify(replay.active)
    assert all(replay.colors[d] == replay.colors[e] for d, e in enumerate(graph.twin))
    return len(graph.darts), reduced_vertices, len(holes), positive, epochs, rounds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('oracle', type=Path)
    parser.add_argument('--limit', type=int, default=3)
    parser.add_argument('--perturbations', type=int, default=8)
    parser.add_argument('--from-theta', action='store_true',
                        help='color the closed batch from Theta without using the oracle colors')
    args = parser.parse_args()
    if args.limit < 1 or args.perturbations < 0:
        parser.error('Expected a positive limit and a nonnegative perturbation count')
    print('map vertices reduced_vertices holes initially_positive epochs rounds')
    with args.oracle.open() as stream:
        for number, line in enumerate(islice(stream, args.limit), 1):
            print(number, *audit(json.loads(line), args.perturbations, args.from_theta), flush=True)


if __name__ == '__main__':
    main()
