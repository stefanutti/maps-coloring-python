#!/usr/bin/env python3
"""Measurements behind the S12 strategy.

The catalogue command checks that every configuration is D-reducible with the C
program d_reducibility.c. The coverage command looks for steps without a
guarantee. The splits command joins maps along short cuts and leaves out a part
of the catalogue, so that S12 has to cut them. The document
docs/proof/short_separating_cycles-v1.md lists the commands and results.
"""

import argparse
from collections import Counter, defaultdict
from pathlib import Path
import random
import subprocess
import sys
import tempfile
from time import monotonic

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parent)]

from ct_graph_utils import is_well_colored
from certified_waves_study import expand_ranges, icosahedral_map, perturb, read_map
import even_face_wave_unavoidable as unavoidable
from reducible_configurations import CATALOGUE, large_catalogue, large_patterns, parse_configuration, walk_boundary
from reducible_first_study import run


# ----------------------------------------------------------------- catalogue

def checker_line(number, configuration):
    """Write a configuration for the C program."""
    faces = parse_configuration(configuration)
    outgoing, outside = walk_boundary(faces)
    ring = len(outgoing)
    rows = [[ring + other for other in face if other is not None] + sorted(around) for face, around in zip(faces, outside)]
    return ' '.join(map(str, [number, ring, len(faces)] + [value for row in rows for value in (len(row), *row)]))


def check_batch(task):
    program, lines = task
    output = subprocess.run([program], input='\n'.join(lines), capture_output=True, text=True, check=True).stdout
    return [(row.split(' left ')[0].split(), row.split(' left ')[1] == '0') for row in output.splitlines()]


def catalogue(options):
    chosen = [name for names in (*CATALOGUE.values(), *large_catalogue().values()) for name in names][::options.every]
    levels, reducible, checked = defaultdict(int), 0, Counter()
    with tempfile.TemporaryDirectory() as folder:
        program = str(Path(folder) / 'd_reducibility')
        subprocess.run([options.compiler, '-O3', '-o', program, str(Path(__file__).with_name('d_reducibility.c'))], check=True)
        lines = [checker_line(i, name) for i, name in enumerate(chosen)]
        batches = 4 * options.jobs
        for rows in run(options.jobs, check_batch, [(program, lines[i::batches]) for i in range(min(batches, len(lines)))]):
            for (_, ring, _, _, *sizes), complete in rows:
                checked[int(ring)] += 1
                reducible += complete
                levels[int(ring)] = max(levels[int(ring)], len(sizes))
    print('configurations by ring', dict(sorted(checked.items())))
    print('highest level by ring', dict(sorted(levels.items())))
    print(f'D-reducible: {reducible} of {len(chosen)}')


# ------------------------------------------------------------- whole traces

class PerturbedState(unavoidable.SplitState):
    """A coloring that changes at random before each certified step and each split."""
    rng, switches = random.Random(0), 0

    def restore_last(self, result, left):
        if self.switches and (result.certificates[left - 1] is not None or left - 1 in result.splits):
            perturb(self, self.rng, self.switches)
        return super().restore_last(result, left)


def leave_out(catalogue):
    """Give S12 the full catalogue, the one of S11 or none."""
    if catalogue != 'full':
        unavoidable.large_catalogue = dict
    if catalogue == 'none':
        unavoidable.patterns = dict


def prefer(ring):
    """Try a ring size before the smaller ones, to exercise the large configurations."""
    listed = unavoidable.UnavoidableReduction.catalogue

    def reordered(reduction):
        yield ring, large_patterns(ring)
        yield from listed(reduction)
    unavoidable.UnavoidableReduction.catalogue = reordered


def nested(sides):
    return max((1 + nested(side['splits']) for side in sides), default=0)


def closings(sides):
    return sum((Counter([side['other_closing']]) + closings(side['splits']) for side in sides), Counter())


def one_map(faces, seed=0, switches=0):
    """Reduce and color a map. Return the counters and the maxima."""
    PerturbedState.rng, PerturbedState.switches = random.Random(seed), switches
    unavoidable.SplitState = PerturbedState
    stats = {}
    result = unavoidable.reduce_to_theta_unavoidable(faces, stats)
    reconstruction = unavoidable.reconstruct_tait_unavoidable(result)
    colored = (reconstruction['status'] == 'SUCCESS'
               and is_well_colored(result.initial.graph(dict(reconstruction['edge_colors']))))
    row = Counter(maps=1, certified=reconstruction['certified'], colored=colored)
    row.update({name.replace('SELECT-S12-', ''): count for name, count in stats.items()
                if any(part in name for part in ('RING', 'SPLIT', 'OPEN'))})
    row.update({f'closing {name}': count for name, count in closings(reconstruction['splits']).items()})
    return row, {'most rounds': reconstruction['rules'].get('longest_configuration', 0),
                 'longest merged face': stats['S12-MAX-FACE'], 'nested splits': nested(reconstruction['splits'])}


def report(partials):
    total, highest = Counter(), Counter()
    for row, most in partials:
        total.update(row)
        highest |= Counter(most)
    print(dict(sorted(total.items())), dict(highest))


def coverage_one(task):
    catalogue, ring, spec, switches = task
    leave_out(catalogue)
    if ring is not None:
        prefer(ring)
    began = monotonic()
    row, most = one_map(read_map(spec), switches=switches)
    print(spec, dict(row), dict(most), f'{monotonic() - began:.1f} s', flush=True)
    return row, most


def coverage(options):
    report(run(options.jobs, coverage_one, [(options.catalogue, options.ring, spec, options.perturb)
                                                 for spec in expand_ranges(options.maps)]))


# ------------------------------------------------------- maps with short cuts

def successors(faces):
    """For every vertex, map each neighbor to the next one along the face that arrives from it."""
    turns = defaultdict(dict)
    for face in faces:
        for (u, v), (_, w) in zip(face, face[1:] + face[:1]):
            turns[v][u] = w
    return turns


def open_edges(turns, hole):
    """List the edges from the rest of a map to a hole, in cyclic order."""
    first = next((v, u) for v in turns for u in turns[v] if v not in hole and u in hole)
    order, (v, u) = [], first
    while not order or (v, u) != first:
        order.append((v, u))
        u = turns[v][u]
        while u not in hole:
            v, u = u, turns[u][v]
    return order


def random_hole(faces, size, rng):
    """Choose what to cut out: nothing but an edge, a vertex, an edge with its ends, a path or a pentagon."""
    face = rng.choice(faces)
    i = rng.randrange(len(face))
    path = [face[i - j][0] for j in range(3)]
    pentagons = [face for face in faces if len(face) == 5]
    if size == 5 and pentagons and rng.random() < 0.5:
        path = [u for u, _ in rng.choice(pentagons)]
    return set(path if size == 5 else path[:size - 2]), face[i]


def glued(sides, shift):
    """Join the open edges of two maps, each with its hole. An empty hole opens the given edge."""
    merged, opened = {}, []
    for side, (faces, hole, (u, v)) in enumerate(sides):
        turns = successors([[((side, u), (side, v)) for u, v in face] for face in faces])
        hole = {(side, vertex) for vertex in hole}
        opened.append(open_edges(turns, hole) if hole else [((side, u), (side, v)), ((side, v), (side, u))])
        merged.update((vertex, around) for vertex, around in turns.items() if vertex not in hole)
    first, second = opened
    names = {}
    # Seen from the second side the open edges follow in the opposite order.
    for i, (v, u) in enumerate(first):
        x, y = second[(shift - i) % len(second)]
        names[v, u], names[x, y] = x, v
    turns = {v: {names.get((v, u), u): names.get((v, w), w) for u, w in around.items()} for v, around in merged.items()}
    number = {vertex: i for i, vertex in enumerate(turns, 1)}
    faces, visited = [], set()
    for dart in ((u, v) for v, around in turns.items() for u in around):
        if dart not in visited:
            face = []
            while dart not in visited:
                visited.add(dart)
                face.append(dart)
                u, v = dart
                dart = v, turns[v][u]
            faces.append([(number[u], number[v]) for u, v in face])
    return faces


def glued_map(seed, pieces, size=None):
    """Join some small maps without faces below five along cuts of two to five edges."""
    rng = random.Random(seed)
    small = [lambda: icosahedral_map(1, 0), lambda: icosahedral_map(1, 1), lambda: icosahedral_map(2, 0),
             lambda: icosahedral_map(2, 1), lambda: icosahedral_map(2, 1, 6, rng.randrange(1000))]
    faces = rng.choice(small)()
    for _ in range(pieces - 1):
        edges = size or rng.randrange(2, 6)
        faces = glued([(piece, *random_hole(piece, edges, rng)) for piece in (faces, rng.choice(small)())], rng.randrange(edges))
    return faces


def splits_one(task):
    catalogue, seed, pieces, switches = task
    leave_out(catalogue)
    return one_map(glued_map(seed, pieces), seed, switches)


def splits(options):
    report(run(options.jobs, splits_one, [(options.catalogue, seed, options.pieces, options.perturb)
                                          for seed in range(options.count)]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs', type=int, default=8)
    commands = parser.add_subparsers(dest='command', required=True)
    command = commands.add_parser('catalogue', help='check that the configurations are D-reducible')
    command.add_argument('--every', type=int, default=1, help='check one configuration out of so many')
    command.add_argument('--compiler', default='cc')
    command.set_defaults(function=catalogue)
    command = commands.add_parser('coverage', help='steps without a guarantee and splits on the given maps')
    command.add_argument('maps', nargs='+', help='as in certified_waves_study.py')
    command.add_argument('--ring', type=int, choices=range(12, 17), help='try the configurations with this ring size first')
    command.set_defaults(function=coverage)
    command = commands.add_parser('splits', help='maps joined along cuts of two to five edges')
    command.add_argument('--count', type=int, default=200)
    command.add_argument('--pieces', type=int, default=2, help='maps joined in each one')
    command.set_defaults(function=splits)
    for name in ('coverage', 'splits'):
        commands.choices[name].add_argument('--catalogue', choices=('full', 'small', 'none'),
                                            default='full' if name == 'coverage' else 'none')
        commands.choices[name].add_argument('--perturb', type=int, default=0, help='random switches before each certified step and split')
    options = parser.parse_args()
    options.function(options)


if __name__ == '__main__':
    main()
