#!/usr/bin/env python3
"""Measurements behind the S10 selection rule.

A mutable half-edge map applies the S10 rule, or a variant of it, to many maps
quickly. The Tait inverse is the one of the production module. The document
docs/proof/reducible_first_even_waves-v1.md lists the commands and results.
"""

import argparse
from collections import Counter, defaultdict
from dataclasses import replace
import json
from multiprocessing import Pool
from pathlib import Path
import random
import subprocess
import sys
from time import monotonic
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from converters import ct_create_random_maps_from_2v as random_maps
from ct_graph_utils import VALID_COLORS, is_well_colored
from even_face_wave import Candidate, WaveState, _try_move, reduce_to_theta
from even_face_wave_reducible import (TaitState, reconstruct_tait_reducible_first, reduce_to_theta_reducible_first,
                                      reinsert, restore_colors)
from even_face_wave_tait import reconstruct_tait, restore_digon_colors, restore_merger_colors


# ---------------------------------------------------------------- input maps

def faces_from_rotation(rotation):
    """Convert a triangulation, given by clockwise neighbor lists, to its cubic dual."""
    triangles = {}
    faces = []
    for x, around in enumerate(rotation):
        corners = []
        for i, y in enumerate(around):
            triangle = x, around[(i + 1) % len(around)], y
            smallest = triangle.index(min(triangle))
            corners.append(triangles.setdefault(triangle[smallest:] + triangle[:smallest], len(triangles)))
        faces.append(list(zip(corners, corners[1:] + corners[:1])))
    return faces


def plantri_map(line):
    _, lists = line.split()
    return faces_from_rotation([[ord(c) - 97 for c in item] for item in lists.split(',')])


def sphere_map(points, seed):
    """Dual of the convex hull of random points on the sphere."""
    import numpy as np
    from scipy.spatial import ConvexHull

    position = np.random.default_rng(seed).normal(size=(points, 3))
    position /= np.linalg.norm(position, axis=1)[:, None]
    hull = ConvexHull(position)
    following = defaultdict(dict)
    for (a, b, c), normal in zip(hull.simplices.tolist(), hull.equations[:, :3]):
        if np.dot(np.cross(position[b] - position[a], position[c] - position[a]), normal) > 0:
            b, c = c, b
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            following[x][y] = z
    rotation = []
    for x in range(points):
        around = [min(following[x])]
        while following[x][around[-1]] != around[0]:
            around.append(following[x][around[-1]])
        rotation.append(around)
    return faces_from_rotation(rotation)


def split_map(faces, seed):
    """Random map grown by splitting faces, as in 4ct.py -r2."""
    random_maps.random.seed(seed)
    return random_maps.PlanarGraphGenerator().generate(faces)


def load_map(spec):
    """Read r1:POINTS:SEED, r2:FACES:SEED or PATH[:LINE]."""
    kind, *values = spec.split(':')
    if kind == 'r1':
        return sphere_map(*map(int, values))
    if kind == 'r2':
        return split_map(*map(int, values))
    with open(kind, encoding='utf-8') as stream:
        for i, line in enumerate(stream):
            if i == (int(values[0]) if values else 0):
                return [[tuple(edge) for edge in face] for face in json.loads(line)]
    raise ValueError(f'Missing map: {spec}')


# --------------------------------------------------------- mutable reduction

class MutableMap:
    """Half-edges with faces kept in a disjoint-set forest."""

    def __init__(self, faces):
        state = WaveState.from_faces([[edge[:2] for edge in face] for face in faces])
        order = {}
        for face in faces:
            for u, *_ in face:
                order.setdefault(u, len(order))
        darts = {}
        for edge, _, _ in state.edges:
            darts[edge], darts[-edge] = len(darts), len(darts) + 1
        self.origin = [None] * len(darts)
        self.edge = [0] * len(darts)
        for edge, u, v in state.edges:
            for dart, vertex in ((darts[edge], u), (darts[-edge], v)):
                self.origin[dart] = vertex
                self.edge[dart] = edge
        self.initial_edges = state.edges
        self.next_edge = state.next_edge_id
        self.positive = {edge: darts[edge] for edge, _, _ in state.edges}
        self.twin = [dart ^ 1 for dart in range(len(darts))]
        self.rotation = [0] * len(darts)
        self.face_of = [0] * len(darts)
        self.parent = list(range(len(state.g_faces)))
        self.length = list(map(len, state.g_faces))
        self.inside = [0] * len(state.g_faces)
        self.vertices = state.vertex_count
        self.order = order
        self.alive = set(range(len(state.g_faces)))
        self.steps = []
        for i, face in enumerate(state.g_faces):
            boundary = [darts[dart] for dart in face]
            self.inside[i] = boundary[0]
            for dart, following in zip(boundary, boundary[1:] + boundary[:1]):
                self.face_of[dart] = i
                self.rotation[dart ^ 1] = following
        self.short = defaultdict(set)
        for i, length in enumerate(self.length):
            self.short[length].add(i)

    def face(self, dart):
        face = self.face_of[dart]
        while self.parent[face] != face:
            self.parent[face] = self.parent[self.parent[face]]
            face = self.parent[face]
        return face

    def boundary(self, face):
        first = dart = self.inside[face]
        darts = []
        while not darts or dart != first:
            darts.append(dart)
            dart = self.rotation[self.twin[dart]]
        return darts

    def _boundary_from(self, dart):
        boundary = self.boundary(self.face(dart))
        position = boundary.index(dart)
        return boundary[position:] + boundary[:position]

    def rank(self, dart):
        return self.order[self.origin[dart]], self.order[self.origin[self.twin[dart]]]

    def around(self, face):
        boundary = self.boundary(face)
        neighbors = [self.face(self.twin[dart]) for dart in boundary]
        return [(dart, neighbors[i], neighbors[i - 1], neighbors[(i + 1) % len(boundary)], neighbors.count(neighbors[i]) == 1)
                for i, dart in enumerate(boundary)]

    def shared(self, first, second):
        if self.length[first] > self.length[second]:
            first, second = second, first
        return sum(self.face(self.twin[dart]) == second for dart in self.boundary(first))

    def is_diamond(self, hub, other_hub, tip, other_tip):
        return (self.length[hub] == self.length[other_hub] == self.length[tip] == self.length[other_tip] == 5
                and tip != other_tip and not self.shared(tip, other_tip)
                and all(self.shared(i, j) == 1 for i in (tip, other_tip) for j in (hub, other_hub)))

    def _resize(self, face, change):
        self.short[self.length[face]].discard(face)
        self.length[face] += change
        self.short[self.length[face]].add(face)

    def _region(self, boundary, positions=None):
        region = {self.edge[dart] for dart in boundary}
        return region, [self.origin[dart] for dart in (positions or boundary)]

    def delete(self, dart):
        """Merge the two faces of an edge and record what its inverse needs."""
        ends = dart, self.twin[dart]
        deleted = self.edge[dart]
        first, second = map(self.face, ends)
        small = min(first, second, key=lambda face: self.length[face])
        pentagon = diamond = None
        sides = [next(face for face in (self.face(self.rotation[end]), self.face(self.rotation[self.rotation[end]]))
                      if face not in (first, second)) for end in ends]
        if self.length[small] == 5:
            hubs = [self._boundary_from(end) for end in ends]
            pentagon = self._region(hubs[0] if small == first else hubs[1])
            if self.is_diamond(first, second, *sides):
                tips = [self._boundary_from(self.twin[hub[4]]) for hub in hubs]
                diamond = self._region(hubs[0] + hubs[1] + tips[0] + tips[1],
                                       [hubs[0][3], tips[0][2], tips[0][3], hubs[1][3], tips[1][2], tips[1][3]])
        kind = self.length[small]

        # New edges get the IDs and directions that the production module gives them.
        stars = [(self.rotation[end], self.rotation[self.rotation[end]]) for end in ends]
        links = [self.twin[side] for star in stars for side in star]
        old = {dart: self.edge[dart] for dart in links}
        affected = sorted({self.edge[dart], *old.values()})
        removed = tuple((edge, self.origin[self.positive[edge]], self.origin[self.twin[self.positive[edge]]]) for edge in affected)
        for star in stars:
            outer = [self.twin[side] for side in star]
            self.twin[outer[0]], self.twin[outer[1]] = outer[1], outer[0]
        gone = {self.origin[end] for end in ends}
        self.vertices -= 2
        large = second if small == first else first
        self.short[self.length[small]].discard(small)
        self.alive.discard(small)
        self.parent[small] = large
        self._resize(large, self.length[small] - 4)
        for face in sides:
            self._resize(face, -1)
        links = [link for link in links if self.origin[link] not in gone]
        for link in links:
            self.inside[self.face(link)] = link
        created = []
        by_first = sorted(links, key=lambda link: (old[link], link != self.positive[old[link]]))
        for link in by_first:
            other = self.twin[link]
            if by_first.index(link) < by_first.index(other):
                path = (old[link], old[other])
                if kind == 2:
                    path += tuple(set(affected) - {self.edge[dart], *path})
                self.edge[link] = self.edge[other] = self.next_edge
                self.positive[self.next_edge] = link
                created.append(((self.next_edge, self.origin[link], self.origin[other]), path))
                self.next_edge += 1
        self.steps.append((kind, deleted, removed, tuple(created), pentagon, diamond, self.vertices // 2 + 3))
        return large


VARIANTS = {
    's10': lambda diamond, sides, neighbor, near, rank: (not diamond, sides, -neighbor, rank),
    'no-diamond': lambda diamond, sides, neighbor, near, rank: (sides, -neighbor, rank),
    'first': lambda diamond, sides, neighbor, near, rank: (rank,),
    'small-neighbor': lambda diamond, sides, neighbor, near, rank: (not diamond, sides, neighbor, rank),
    'large-sides': lambda diamond, sides, neighbor, near, rank: (not diamond, -sides, neighbor, rank),
    'near-wave': lambda diamond, sides, neighbor, near, rank: (not diamond, not near, sides, -neighbor, rank),
    'any-parity': lambda diamond, sides, neighbor, near, rank: (not diamond, sides, -neighbor, rank),
}


def reduce_map(faces, variant='s10'):
    """Apply the S10 selection, or one variant of the pentagon score."""
    state = MutableMap(faces)
    score = VARIANTS[variant]
    parity = variant != 'any-parity'
    length = state.length
    last = None
    while state.vertices > 2:
        small = next((state.short[size] for size in (2, 3, 4) if state.short[size]), None)
        if small is not None:
            face = min(small, key=lambda item: min(map(state.rank, state.boundary(item))))
            if length[face] == 4:
                state.delete(min((min(length[a], length[b]), length[a] + length[b], -length[neighbor], state.rank(dart), dart)
                                 for dart, neighbor, a, b, alone in state.around(face) if alone)[-1])
            else:
                state.delete(min(state.boundary(face), key=state.rank))
        else:
            wave = None
            if last is not None:
                wave = state.face(last)
            best = None
            for face in state.short[5]:
                for dart, neighbor, a, b, alone in state.around(face):
                    if alone:
                        hexagon = None
                        if parity and length[neighbor] % 2 == 0:
                            hexagon = next((side for side in (a, b) if length[side] == 6 and state.shared(side, face) == 1
                                            and state.shared(side, neighbor) == 1), None)
                        if not parity or length[neighbor] % 2 or hexagon is not None:
                            key = score(state.is_diamond(face, neighbor, a, b), length[a] + length[b], length[neighbor],
                                        neighbor == wave, state.rank(dart))
                            if best is None or key < best[0]:
                                best = key, dart, hexagon
            _, dart, hexagon = best
            merged = state.delete(dart)
            if hexagon is not None:
                hexagon = state.face(state.inside[hexagon])
                merged = state.delete(next(d for d in state.boundary(hexagon) if state.face(state.twin[d]) == merged))
            last = state.inside[merged]
    return state


# ------------------------------------------------------------------- inverse

def color_map(reduced, rng=None, switches=0):
    """Invert all steps, optionally perturbing the coloring before each pentagon."""
    final = [(edge, u, v) for edge, u, v in _final_edges(reduced)]
    state = TaitState(final, {edge: color for (edge, _, _), color in zip(final, VALID_COLORS)})
    for i in range(len(reduced.steps) - 1, -1, -1):
        length, deleted, removed, created, pentagon, diamond, faces = reduced.steps[i]
        if rng is not None and length == 5:
            for _ in range(switches):
                edge = rng.choice(sorted(state.ends))
                start = state.ends[edge][0]
                color = state.colors[edge]
                pair = color, rng.choice([other for other in VALID_COLORS if other != color])
                state._flip(state._walk(start, edge, pair, (start,))[1], pair)
        state.expand(removed, created)
        if not reinsert(state, deleted, length, lambda: pentagon, lambda: diamond):
            return state, i
    colors = {edge: state.colors[edge] for edge, _, _ in reduced.initial_edges}
    for edges in state.at.values():
        if edges and sorted(colors[edge] for edge in edges) != sorted(VALID_COLORS):
            raise ValueError('Invalid coloring')
    return state, None


def _final_edges(reduced):
    records = {edge: (edge, u, v) for edge, u, v in reduced.initial_edges}
    for _, _, removed, created, *_ in reduced.steps:
        for edge, _, _ in removed:
            del records[edge]
        records.update((record[0], record) for record, _ in created)
    return sorted(records.values())


# ------------------------------------------------------------------ commands

def run(jobs, worker, items):
    with Pool(jobs) as pool:
        yield from pool.imap_unordered(worker, items, chunksize=1)


def hard_mergers(result):
    """Count deletions whose two faces both have length at least five."""
    return sum(min(len(face) for face in move.before.g_faces if edge in face or -edge in face) >= 5
               for move in result.moves for edge in move.selected)


def invert_s9_with_s10_rules(result):
    """Give an S9 trace its own rules first, then the S10 inverse one deletion at a time."""
    colors = {edge: color for (edge, _, _), color in zip(result.final.edges, VALID_COLORS)}
    for restored, move in enumerate(reversed(result.moves)):
        if move.kind == 'digon':
            restore_digon_colors(move, colors)
        else:
            lifted = restore_merger_colors(move, colors) or _invert_singly(move, colors)
            if lifted is None:
                return restored
            colors = lifted
    if not is_well_colored(result.initial.graph(colors)):
        raise ValueError('Invalid coloring')
    return len(result.moves)


def _invert_singly(move, colors):
    singles = []
    before = replace(move.before, wave=None)
    for edge in move.selected:
        index = min((i for i, face in enumerate(before.g_faces) if edge in face or -edge in face),
                    key=lambda i: len(before.g_faces[i]))
        dart = edge if edge in before.g_faces[index] else -edge
        singles.append(_try_move(before, Candidate('single', (dart,), index), 'restart_wave'))
        before = singles[-1].after

    def paths(steps):
        found = {}
        for step in steps:
            for (edge, _, _), path in step.created:
                found[edge] = tuple(old for part in path for old in found.get(abs(part), (abs(part),)))
        return found

    original, sequential = paths([move]), paths(singles)
    by_path = {frozenset(original.get(edge, (edge,))): color for edge, color in colors.items()}
    state = TaitState(before.edges, {edge: by_path[frozenset(sequential.get(edge, (edge,)))] for edge, _, _ in before.edges})
    if all(restore_colors(single, state) for single in reversed(singles)):
        return dict(state.colors)
    return None


def compare_one(task):
    spec, cross = task
    faces = [[edge[:2] for edge in face] for face in load_map(spec)]
    began = monotonic()
    first = reduce_to_theta(faces)
    old = reconstruct_tait(first)
    middle = monotonic()
    second = reduce_to_theta_reducible_first(faces)
    new = reconstruct_tait_reducible_first(second)
    ended = monotonic()
    row = {'map': spec, 'faces': len(faces), 's9': (old['restored_moves'], len(first.moves)), 's9_hard': hard_mergers(first),
           's10': (new['restored_moves'], len(second.moves)), 's10_hard': hard_mergers(second), 'rules': new['rules'],
           'seconds': (round(middle - began, 1), round(ended - middle, 1))}
    if cross:
        row['s9_selection_s10_inverse'] = invert_s9_with_s10_rules(first), len(first.moves)
        # The S9 rules only cover direct lifts, quadrilaterals and two triangles.
        old_rules = reconstruct_tait(second)
        row['s10_selection_s9_inverse'] = old_rules['restored_moves'], len(second.moves)
    return row


def compare(options):
    groups = defaultdict(list)
    for row in run(options.jobs, compare_one, [(spec, options.cross) for spec in options.maps]):
        print(json.dumps(row), flush=True)
        groups[':'.join(row['map'].split(':')[:2]) if row['map'][:2] in ('r1', 'r2') else 'files'].append(row)
    for name, rows in sorted(groups.items()):
        summary = {key: f"{sum(row[key][0] == row[key][1] for row in rows)}/{len(rows)}"
                   for key in ('s9', 's9_selection_s10_inverse', 's10_selection_s9_inverse', 's10') if key in rows[0]}
        means = {key: round(sum(row[key] for row in rows) / len(rows), 1) for key in ('s9_hard', 's10_hard')}
        print(name, 'complete', summary, 'mean', means)


def s10_one(spec):
    began = monotonic()
    reduced = reduce_map(load_map(spec))
    state, blocked = color_map(reduced)
    # Without an open pentagon step the inverse completes for every coloring.
    certified = not any(step[0] == 5 and step[5] is None for step in reduced.steps)
    return spec, len(reduced.steps), blocked, certified, dict(state.rules), round(monotonic() - began, 1)


def only_s10(options):
    total, blocked = Counter(), 0
    for spec, moves, stop, certified, rules, seconds in run(options.jobs, s10_one, options.maps):
        longest = {key: max(total[key], rules.pop(key, 0)) for key in ('longest_diamond', 'longest_rotation')}
        total.update(rules)
        total.update(moves=moves, certified=certified)
        total.update({key: value - total[key] for key, value in longest.items()})
        blocked += stop is not None
        if stop is not None or options.verbose:
            print(spec, moves, 'blocked before step' if stop is not None else 'complete', stop, seconds, flush=True)
    print(f'{len(options.maps) - blocked}/{len(options.maps)} complete', dict(sorted(total.items())))


def variant_one(task):
    spec, variant = task
    reduced = reduce_map(load_map(spec), variant)
    state, blocked = color_map(reduced)
    pentagons = [step for step in reduced.steps if step[0] == 5]
    return variant, blocked is None, len(pentagons), sum(step[5] is not None for step in pentagons), state.rules


def variants(options):
    totals = defaultdict(Counter)
    for name, complete, hard, diamonds, rules in run(options.jobs, variant_one,
                                                     [(spec, name) for name in VARIANTS for spec in options.maps]):
        totals[name].update(maps=1, complete=complete, hard=hard, diamonds=diamonds, rotations=rules['pentagon_rotation'])
        totals[name]['longest'] = max(totals[name]['longest'], rules['longest_rotation'])
    for name in VARIANTS:
        print(f'{name:15}', dict(totals[name]))


def generated(options, order):
    """List the maps of one order, or the lines of a file of maps."""
    if options.plantri is None:
        return Path(order).read_text(encoding='utf-8').splitlines()
    command = [options.plantri, *options.plantri_options.split(), '-a', *str(order).split('/', 1)[:1]]
    command += str(order).split('/', 1)[1:]
    return subprocess.run(command, capture_output=True, text=True, check=True).stdout.split('\n')[:-1]


def presented_again(faces, rng):
    """Shuffle the input order that S10 uses to break ties, and maybe reflect the map."""
    if rng.random() < 0.5:
        faces = [[(v, u) for u, v in reversed(face)] for face in faces]
    starts = [rng.randrange(len(face)) for face in faces]
    return rng.sample([face[i:] + face[:i] for face, i in zip(faces, starts)], len(faces))


def exhaustive_batch(task):
    lines, perturbations, presentations, variant = task
    total, blocked = Counter(), []
    rng = random.Random(zlib.crc32(lines[0].encode()))
    for line, presentation in ((line, i) for line in lines for i in range(presentations + 1)):
        faces = plantri_map(line)
        reduced = reduce_map(presented_again(faces, rng) if presentation else faces, variant)
        open_steps = sum(step[0] == 5 and step[5] is None for step in reduced.steps)
        runs = [(None, 0)] if not perturbations else [(rng, 4)] * perturbations if open_steps else []
        total['maps'] += bool(runs)
        total['certified'] += bool(runs) and not open_steps
        for generator, switches in runs:
            state, stop = color_map(reduced, generator, switches)
            longest = max(total['longest_rotation'], state.rules.pop('longest_rotation', 0))
            state.rules.pop('longest_diamond', None)
            total.update(state.rules)
            total['longest_rotation'] = longest
            total['blocked'] += stop is not None
            if stop is not None:
                blocked.append((line, 'blocked', reduced.steps[stop][6]))
            elif state.rules['pentagon_inner_switch']:
                blocked.append((line, 'inner switch in a map of at most', reduced.steps[0][6]))
    return total, blocked


def exhaustive(options):
    for order in options.orders:
        lines = generated(options, order)
        batches = [lines[i::20 * options.jobs] for i in range(min(len(lines), 20 * options.jobs))]
        total, blocked = Counter(), []
        for partial, stops in run(options.jobs, exhaustive_batch, [(batch, options.perturb, options.shuffle, options.variant)
                                                                       for batch in batches]):
            longest = max(total['longest_rotation'], partial.pop('longest_rotation', 0))
            total.update(partial)
            total['longest_rotation'] = longest
            blocked += stops
        print(order, f'{len(lines)} triangulations', dict(sorted(total.items())), flush=True)
        for (line, event, faces), count in sorted(Counter(blocked).items()):
            print(f'  {count} times, {event}, {faces} faces: {line}')


def predictor_one(task):
    result = reduce_to_theta(plantri_map(task[1]) if task[0] == 'plantri' else sphere_map(*task[1]))
    return task[0], hard_mergers(result), reconstruct_tait(result)['status'] == 'SUCCESS'


def predictor(options):
    tasks = [('plantri', line) for line in generated(options, options.orders[0])]
    tasks += [('sphere', (points, seed)) for points in range(14, 41, 2) for seed in range(100)]
    table = defaultdict(Counter)
    for family, hard, complete in run(options.jobs, predictor_one, tasks):
        table[family, hard][complete] += 1
    for (family, hard), counts in sorted(table.items()):
        maps = sum(counts.values())
        print(f'{family:8} hard mergers {hard:2}  maps {maps:5}  complete {counts[True] / maps:.3f}')


def descent_one(spec):
    """On a known coloring, test whether each deletion carries the coloring down."""
    faces = load_map(spec)
    state = MutableMap(faces)
    color = {edge[:2]: edge[2] for face in faces for edge in face}
    edges = [(edge, u, v) for edge, u, v in state.initial_edges]
    tait = TaitState(edges, {edge: color[u, v] for edge, u, v in edges})
    cycle = {}
    for fixed in VALID_COLORS:
        pair = tuple(other for other in VALID_COLORS if other != fixed)
        for edge, u, _ in edges:
            if tait.colors[edge] == pair[0] and (fixed, edge) not in cycle:
                for other in tait._walk(u, edge, pair, (u,))[1]:
                    cycle[fixed, other] = edge
    table = defaultdict(Counter)
    for dart in range(0, len(state.twin), 2):
        edge = state.edge[dart]
        ends = dart, state.twin[dart]
        fixed = tait.colors[edge]
        descends = cycle[fixed, state.edge[state.rotation[ends[0]]]] == cycle[fixed, state.edge[state.rotation[ends[1]]]]
        short, long = sorted(state.length[state.face(end)] for end in ends)
        sides = sum(state.length[face] for end in ends for face in
                    {state.face(state.rotation[end]), state.face(state.rotation[state.rotation[end]])} - set(map(state.face, ends)))
        table['shorter face', min(short, 9)][descends] += 1
        if short == 5:
            table['pentagon, other face', min(long, 10)][descends] += 1
            table['pentagon, other face parity', 'odd' if long % 2 else 'even'][descends] += 1
            table['pentagon, sum of side lengths', min(sides, 18)][descends] += 1
        else:
            table['both at least 6, parity', 'equal' if (short + long) % 2 == 0 else 'different'][descends] += 1
    return table


def descent(options):
    table = defaultdict(Counter)
    for partial in run(options.jobs, descent_one, options.maps):
        for key, counts in partial.items():
            table[key].update(counts)
    for (name, value), counts in sorted(table.items(), key=lambda item: (item[0][0], str(item[0][1]).zfill(9))):
        edges = sum(counts.values())
        print(f'{name:32} {value!s:10} edges {edges:8}  descends {counts[True] / edges:.3f}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs', type=int, default=8)
    commands = parser.add_subparsers(dest='command', required=True)
    for name, function, text in (('compare', compare, 'S9 and S10 from the production modules'),
                                 ('s10', only_s10, 'S10 alone, with the fast reduction'),
                                 ('variants', variants, 'variants of the pentagon score'),
                                 ('descent', descent, 'structure and descent on colored maps')):
        command = commands.add_parser(name, help=text)
        command.add_argument('maps', nargs='+', help='r1:POINTS:SEED, r2:FACES:SEED or PATH[:LINE]; A-B expands a range')
        command.set_defaults(function=function)
        if name == 'compare':
            command.add_argument('--cross', action='store_true', help='also exchange the two inverses')
        if name == 's10':
            command.add_argument('--verbose', action='store_true')
    for name, function, text in (('exhaustive', exhaustive, 'S10 on all triangulations of the given orders'),
                                 ('predictor', predictor, 'S9 completion against its hard mergers')):
        command = commands.add_parser(name, help=text)
        command.add_argument('orders', nargs='+', help='plantri order, optionally ORDER/PART/PARTS, or a file without --plantri')
        command.add_argument('--plantri', help='path of the plantri executable')
        command.add_argument('--plantri-options', default='-m5 -c3')
        command.set_defaults(function=function)
        if name == 'exhaustive':
            command.add_argument('--perturb', type=int, default=0, help='random colorings per map with an open pentagon step')
            command.add_argument('--shuffle', type=int, default=0, help='further input orders of every map')
            command.add_argument('--variant', choices=VARIANTS, default='s10', help='pentagon score to use')
    options = parser.parse_args()
    if hasattr(options, 'maps'):
        expanded = []
        for spec in options.maps:
            head, _, tail = spec.rpartition(':')
            first, dash, last = tail.partition('-')
            if head and dash and first.isdigit() and last.isdigit():
                expanded += [f'{head}:{i}' for i in range(int(first), int(last) + 1)]
            else:
                expanded.append(spec)
        options.maps = expanded
    options.function(options)


if __name__ == '__main__':
    main()
