#!/usr/bin/env python3
"""Measurements behind the S11 strategy.

The catalogue command enumerates the D-reducible configurations again, without
reading the catalogue of the production module. The other commands count the
steps without a guarantee and exercise the inverse on perturbed colorings. The
document docs/proof/certified_even_waves-v1.md lists the commands and results.
"""

import argparse
from collections import Counter, defaultdict
from pathlib import Path
import random
import sys
from time import monotonic
import zlib

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parent)]

from ct_graph_utils import VALID_COLORS, is_well_colored
from even_face_wave_certified import ConfigurationState, reconstruct_tait_certified, reduce_to_theta_certified
from even_face_wave_reducible import restore_colors
from reducible_configurations import CATALOGUE, parse_configuration, reducibility_levels, walk_boundary
from reducible_first_study import faces_from_rotation, generated, load_map, plantri_map, presented_again, run


# --------------------------------------------------------------- enumeration

def readings(faces):
    """Yield every order in which a configuration can be read from one of its inner sides."""
    for start, face in enumerate(faces):
        for side, neighbor in enumerate(face):
            if neighbor is not None:
                for turn in (1, -1):
                    yield start, side, turn


def read(faces, start, side, turn):
    order, number, words = [(start, side)], {start: 0}, []
    for i, base in order:
        word = ''
        for offset in range(len(faces[i])):
            neighbor = faces[i][(base + turn * offset) % len(faces[i])]
            if neighbor is not None and neighbor not in number:
                number[neighbor] = len(order)
                order.append((neighbor, faces[neighbor].index(i)))
            word += '-' if neighbor is None else chr(ord('a') + number[neighbor])
        words.append(word)
    return ' '.join(words)


def canonical(faces):
    """Name a configuration independently of its reading and of its orientation."""
    return min((read(faces, *reading) for reading in readings(faces)), default='-----')


def attach(faces, i, j, length):
    """Add the outside face across one side; return None when it does not fit."""
    run_of_sides = [(i, j)]
    for turn in (1, -1):
        a, b = i, j
        while faces[a][(b + turn) % len(faces[a])] is not None:
            neighbor = faces[a][(b + turn) % len(faces[a])]
            a, b = neighbor, (faces[neighbor].index(a) + turn) % len(faces[neighbor])
            if faces[a][b] is not None or (a, b) in run_of_sides:
                return None
            run_of_sides = run_of_sides + [(a, b)] if turn == 1 else [(a, b)] + run_of_sides
    around = [a for a, _ in run_of_sides]
    if length <= len(around) or len(set(around)) < len(around):
        return None
    larger = [face[:] for face in faces]
    for a, b in run_of_sides:
        larger[a][b] = len(faces)
    return larger + [around[::-1] + [None] * (length - len(around))]


def ring_size(faces):
    return sum(face[j] is None and face[j - 1] is None for face in faces for j in range(len(face)))


def contains(faces, smaller):
    """Look for a configuration, read from its first side, inside a larger one."""
    for start, side, turn in readings(faces):
        entries, base, matched = {0: start}, {0: side}, True
        for i, word in enumerate(smaller):
            face = faces[entries[i]] if matched else ()
            matched = matched and len(face) == len(word)
            for offset, expected in enumerate(word if matched else ()):
                neighbor = face[(base[i] + turn * offset) % len(face)]
                if expected is not None and matched:
                    if neighbor is None:
                        matched = False
                    elif expected not in entries:
                        entries[expected] = neighbor
                        base[expected] = faces[neighbor].index(entries[i])
                        matched = list(entries.values()).count(neighbor) == 1
                    else:
                        matched = entries[expected] == neighbor
        # The faces outside the smaller configuration must really be outside it.
        if matched and all(expected is not None or faces[entries[i]][(base[i] + turn * offset) % len(word)] not in entries.values()
                           for i, word in enumerate(smaller) for offset, expected in enumerate(word)):
            return True
    return False


def has_even_step(faces):
    """Look for a pentagon side with an odd neighbor, or with an even one and a hexagon at its end."""
    return any(len(faces[neighbor]) % 2 or any(end is not None and len(faces[end]) == 6 for end in (face[j - 1], face[(j + 1) % 5]))
               for face in faces if len(face) == 5 for j, neighbor in enumerate(face) if neighbor is not None)


def examine(task):
    """Classify one configuration and list those with one more face."""
    name, ring, slack, longest, known = task
    faces = parse_configuration(name)
    if any(contains(faces, smaller) for smaller in known):
        return name, 'contains', []
    kind = 'larger ring'
    if ring_size(faces) <= ring:
        try:
            reducibility_levels(name)
            if has_even_step(faces):
                return name, 'reducible', []
            kind = 'reducible without an even step'
        except ValueError:
            kind = 'not reducible'
    grown = [attach(faces, i, j, length) for i, face in enumerate(faces) for j, side in enumerate(face) if side is None
             for length in range(5, longest + 1)]
    return name, kind, sorted({canonical(larger) for larger in grown if larger is not None and 0 < ring_size(larger) <= ring + slack})


def drop_containing(task):
    """Return the canonical name of a configuration, or None if it contains another one of the list."""
    name, listed = task
    faces = parse_configuration(name)
    smaller = [other for other in map(parse_configuration, listed) if len(other) < len(faces)]
    return None if any(contains(faces, other) for other in smaller) else canonical(faces)


def catalogue(options):
    """Grow configurations one face at a time and keep the minimal reducible ones."""
    longest = options.ring + 1
    current, found, kinds, size = ['-----'], [], Counter(), 1
    while current and size <= options.faces:
        following = set()
        known = [parse_configuration(name) for name in found]
        for name, kind, larger in run(options.jobs, examine, [(name, options.ring, options.slack, longest, known) for name in current]):
            kinds[kind] += 1
            following.update(larger)
            if kind == 'reducible':
                found.append(name)
        current, size = sorted(following), size + 1
    # At a larger ring, a configuration with fewer faces can replace one of the catalogue.
    listed = [name for ring, names in CATALOGUE.items() if ring <= options.ring for name in names]
    expected = run(options.jobs, drop_containing, [(name, listed) for name in listed])
    rings = Counter(len(walk_boundary(parse_configuration(name))[0]) for name in found)
    print(f'ring at most {options.ring}, intermediate discs up to {options.ring + options.slack}, faces up to length {longest}:',
          dict(kinds), 'by ring', dict(sorted(rings.items())))
    print('enumeration', f'stopped at {options.faces} faces with {len(current)} left' if current else 'exhausted')
    print('same as the catalogue:', {name for name in expected if name is not None} == set(found))


# ------------------------------------------------------------ whole traces

def icosahedral_map(m, n, flips=0, seed=0):
    """Map with twelve pentagons, as far apart as possible, and only hexagons besides them.

    Every flip then replaces an edge of the map by the crosswise one, as long as
    no face gets below five.
    """
    import numpy as np
    from scipy.spatial import ConvexHull

    golden = (1 + 5 ** 0.5) / 2
    corners = np.array([point for a in (-1, 1) for b in (-golden, golden) for point in ((0, a, b), (a, b, 0), (b, 0, a))])
    size = m * m + m * n + n * n
    points = {}
    for i, j, k in ConvexHull(corners).simplices:
        a, b, c = corners[[i, j, k]]
        if np.dot(np.cross(b - a, c - a), a) < 0:
            b, c = c, b
        # The face of the icosahedron is the triangle (0,0), (m,n), (-n,m+n) of the triangular lattice.
        for x in range(-size, size + 1):
            for y in range(-size, size + 1):
                along_b, along_c = x * (m + n) + y * n, y * m - x * n
                if along_b >= 0 and along_c >= 0 and along_b + along_c <= size:
                    point = a + (along_b * (b - a) + along_c * (c - a)) / size
                    point /= np.linalg.norm(point)
                    points.setdefault(tuple(np.round(point, 6)), point)
    position = np.array(list(points.values()))
    hull = ConvexHull(position)
    following = defaultdict(dict)
    for (a, b, c), normal in zip(hull.simplices.tolist(), hull.equations[:, :3]):
        if np.dot(np.cross(position[b] - position[a], position[c] - position[a]), normal) > 0:
            b, c = c, b
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            following[x][y] = z
    rotation = []
    for around in (following[x] for x in range(len(position))):
        cycle = [min(around)]
        while around[cycle[-1]] != cycle[0]:
            cycle.append(around[cycle[-1]])
        rotation.append(cycle)
    rng = random.Random(seed)
    while flips:
        x = rng.randrange(len(rotation))
        i = rng.randrange(len(rotation[x]))
        y, a, b = rotation[x][i], rotation[x][i - 1], rotation[x][(i + 1) % len(rotation[x])]
        if min(len(rotation[x]), len(rotation[y])) > 5 and b not in rotation[a]:
            rotation[x].remove(y)
            rotation[y].remove(x)
            # Around a the triangle a, x, y puts x and y next to each other, and the same holds for b.
            for corner, other in ((a, b), (b, a)):
                j, k = rotation[corner].index(x), rotation[corner].index(y)
                rotation[corner].insert(max(j, k) if abs(j - k) == 1 else len(rotation[corner]), other)
            flips -= 1
    return faces_from_rotation(rotation)


def read_map(spec):
    """Read the maps of the S10 study, also when they carry colors, and ico:M:N[:FLIPS:SEED]."""
    kind, *values = spec.split(':')
    if kind == 'ico':
        return icosahedral_map(*map(int, values))
    return [[edge[:2] for edge in face] for face in load_map(spec)]


def perturb(state, rng, switches):
    """Switch some random bicolored cycles of a complete coloring."""
    for _ in range(switches):
        edge = rng.choice(sorted(state.ends))
        start = state.ends[edge][0]
        pair = state.colors[edge], rng.choice([color for color in VALID_COLORS if color != state.colors[edge]])
        state._flip(state._walk(start, edge, pair, (start,))[1], pair)


def invert_perturbed(result, rng, switches):
    """Invert a trace after random switches before each certified step."""
    state = ConfigurationState(result.final.edges, {edge: color for (edge, _, _), color in zip(result.final.edges, VALID_COLORS)})
    left = len(result.moves)
    while left:
        certificate = result.certificates[left - 1]
        if certificate is None:
            if not restore_colors(result.moves[left - 1], state):
                return state.rules, False
            left -= 1
        else:
            perturb(state, rng, switches)
            state.restore_step(result.moves[left - certificate.moves:left], certificate)
            left -= certificate.moves
    if not is_well_colored(result.initial.graph(state.colors)):
        raise ValueError('Invalid coloring')
    return state.rules, True


def one_map(faces, rng=None, switches=0):
    stats = {}
    result = reduce_to_theta_certified(faces, stats)
    row = Counter({name.removeprefix('SELECT-S11-'): count for name, count in stats.items() if name.startswith('SELECT-')})
    if rng is None:
        reconstruction = reconstruct_tait_certified(result)
        rules, complete = Counter(reconstruction['rules']), reconstruction['status'] == 'SUCCESS'
    else:
        rules, complete = invert_perturbed(result, rng, switches)
    row.update(maps=1, moves=len(result.moves), complete=complete, certified=not result.open_steps)
    return row, rules['longest_configuration'], stats['S11-MAX-FACE']


def add(total, partial):
    row, rounds, longest = partial
    total.update(row)
    total['most rounds'] = max(total['most rounds'], rounds)
    total['longest merged face'] = max(total['longest merged face'], longest)


def coverage_one(spec):
    began = monotonic()
    return spec, one_map(read_map(spec)), round(monotonic() - began, 1)


def coverage(options):
    groups = defaultdict(Counter)
    for spec, partial, seconds in run(options.jobs, coverage_one, options.maps):
        add(groups[':'.join(spec.split(':')[:2]) if spec[:2] in ('r1', 'r2') else 'icosahedral' if spec.startswith('ico:') else 'files'], partial)
        if options.verbose or not partial[0]['certified']:
            print(spec, dict(partial[0]), f'{seconds} s', flush=True)
    for name, total in sorted(groups.items()):
        print(name, dict(sorted(total.items())))


def exhaustive_batch(task):
    lines, shuffles, perturbations = task
    total = Counter()
    rng = random.Random(zlib.crc32(lines[0].encode()))
    for line in lines:
        faces = plantri_map(line)
        for presentation in range(shuffles + 1):
            presented = presented_again(faces, rng) if presentation else faces
            add(total, one_map(presented))
            for _ in range(perturbations):
                add(total, one_map(presented, rng, 6))
    return total


def exhaustive(options):
    for order in options.orders:
        lines = generated(options, order)
        total = Counter()
        for partial in run(options.jobs, exhaustive_batch, [(lines[i::20 * options.jobs], options.shuffle, options.perturb)
                                                            for i in range(min(len(lines), 20 * options.jobs))]):
            highest = {key: max(total[key], partial.pop(key)) for key in ('most rounds', 'longest merged face')}
            total.update(partial)
            total.update({key: value - total[key] for key, value in highest.items()})
        print(order, f'{len(lines)} triangulations', dict(sorted(total.items())), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs', type=int, default=8)
    commands = parser.add_subparsers(dest='command', required=True)
    command = commands.add_parser('catalogue', help='enumerate the configurations from scratch and compare them')
    command.add_argument('--ring', type=int, default=max(CATALOGUE), help='largest ring size')
    command.add_argument('--slack', type=int, default=0, help='how much the ring may exceed the limit while a disc grows')
    command.add_argument('--faces', type=int, default=12, help='largest number of faces')
    command.set_defaults(function=catalogue)
    command = commands.add_parser('coverage', help='steps without a guarantee on the given maps')
    command.add_argument('maps', nargs='+', help='r1:POINTS:SEED, r2:FACES:SEED, ico:M:N[:FLIPS:SEED] or PATH[:LINE]; A-B expands a range')
    command.add_argument('--verbose', action='store_true')
    command.set_defaults(function=coverage)
    command = commands.add_parser('exhaustive', help='S11 on all triangulations of the given orders')
    command.add_argument('orders', nargs='+', help='plantri order, optionally ORDER/PART/PARTS, or a file without --plantri')
    command.add_argument('--plantri', help='path of the plantri executable')
    command.add_argument('--plantri-options', default='-m5 -c3')
    command.add_argument('--shuffle', type=int, default=0, help='further input orders of every map')
    command.add_argument('--perturb', type=int, default=0, help='runs per map with random switches before each certified step')
    command.set_defaults(function=exhaustive)
    options = parser.parse_args()
    if hasattr(options, 'maps'):
        options.maps = expand_ranges(options.maps)
    options.function(options)


def expand_ranges(specs):
    expanded = []
    for spec in specs:
        head, _, tail = spec.rpartition(':')
        first, dash, last = tail.partition('-')
        if head and dash and first.isdigit() and last.isdigit():
            expanded += [f'{head}:{i}' for i in range(int(first), int(last) + 1)]
        else:
            expanded.append(spec)
    return expanded


if __name__ == '__main__':
    main()
