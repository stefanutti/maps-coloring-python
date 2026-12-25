"""Recognize disk reductions directly in the rotation of a cubic map."""

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import cache
from itertools import islice
import json
from pathlib import Path

from birkhoff_primal_patch import canonical
from compare_primal_starts import diamond_reduction
from primal_batched_kempe import Hole, close_batch, restore
from primal_five_pentagons import direct_words_edges
from primal_fullerene_replay import Replay, face_edges
from primal_six_large_wheels import boundary_ranks
from rooted_theta_ears import PlaneMap


@dataclass(frozen=True)
class Disk:
    name: str
    faces: tuple
    corners: tuple
    edges: tuple
    ports: tuple
    root: int
    start: int
    key: tuple


def disk_from_faces(name, rings):
    """Compile cycles of neighboring faces into vertices, edges and ordered legs."""
    numbers = {}
    corners = []
    edges = {}
    contour = {}
    for face, neighbors in enumerate(rings):
        labels = [tuple(sorted((face, neighbors[i - 1], other))) for i, other in enumerate(neighbors)]
        ring = tuple(numbers.setdefault(label, len(numbers)) for label in labels)
        corners.append(ring)
        for i, other in enumerate(neighbors):
            u, v = ring[i], ring[(i + 1) % len(ring)]
            edges.setdefault(tuple(sorted((u, v))), None)
            if not rings[other]:
                assert u not in contour
                contour[u] = v

    degree = Counter(v for edge in edges for v in edge)
    border = [next(iter(contour))]
    for _ in range(len(contour) - 1):
        border.append(contour[border[-1]])
    assert len(set(border)) == len(border) and contour[border[-1]] == border[0]
    ports = tuple(v for v in border if degree[v] == 2)
    assert len(numbers) - len(ports) == 2 * (sum(bool(ring) for ring in rings) - 1)
    assert all(degree[v] == (2 if v in ports else 3) for v in numbers.values())

    anchors = []
    for face, neighbors in enumerate(rings):
        for start in range(len(neighbors)):
            consecutive = []
            for step in range(3):
                length = len(rings[neighbors[(start + step) % len(neighbors)]])
                if not length:
                    break
                consecutive.append(length)
            anchors.append((len(consecutive), -face, -start, tuple(consecutive)))
    _, reverse_face, reverse_start, prefix = max(anchors)
    root, start = -reverse_face, -reverse_start
    return Disk(name, rings, tuple(corners), tuple(edges), ports, root, start,
                (len(rings[root]), *prefix))


def double_hexagon():
    """The ten cells around two adjacent centers in the hexagonal tiling."""
    directions = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))

    def adjacent(cell):
        a, b = cell
        return tuple((a + da, b + db) for da, db in directions)

    inside = set(adjacent((0, 0))) | set(adjacent((1, 0)))
    surrounding = {other for cell in inside for other in adjacent(cell)} - inside
    cells = sorted(surrounding) + sorted(inside)
    index = {cell: i for i, cell in enumerate(cells)}
    rings = tuple(tuple(index[other] for other in adjacent(cell)) if cell in inside else ()
                  for cell in cells)
    return disk_from_faces('double-hexagon', rings)


def read_catalogue(directory):
    for file in sorted(directory.glob('*.conf')):
        header, *rows = [tuple(map(int, line.split())) for line in file.read_text().splitlines() if line.strip()]
        total, length = header
        rings = [()] * total
        for face, size, *neighbors in rows:
            assert length < face <= total and size == len(neighbors)
            rings[face - 1] = tuple(other - 1 for other in neighbors)
        model = disk_from_faces(file.stem, tuple(rings))
        assert len(model.ports) == length
        yield model


@dataclass(frozen=True)
class Placement:
    model: Disk
    vertices: frozenset
    legs: tuple
    orientation: int


class RotationIndex:
    def __init__(self, graph):
        self.graph = graph
        self.positions = [0] * len(graph.twin)
        for ring in graph.boundaries:
            for i, d in enumerate(ring):
                self.positions[d] = i
        self.neighbors = [[graph.face[graph.twin[d]] for d in ring] for ring in graph.boundaries]
        self.sizes = tuple(map(len, graph.boundaries))

    def match(self, model, root, start, direction):
        graph = self.graph
        offsets = {model.root: (root, start - direction * model.start)}
        image = {model.root: root}
        occupied = {root}
        pending = [model.root]
        vertices = {}
        darts = set()
        for face in pending:
            current, shift = offsets[face]
            ring = graph.boundaries[current]
            neighbors = model.faces[face]
            if len(ring) != len(neighbors):
                return None
            for i, other in enumerate(neighbors):
                d = ring[(shift + direction * i) % len(ring)]
                e = graph.twin[d]
                across = graph.face[e]
                if image.setdefault(other, across) != across:
                    return None
                if model.faces[other] and other not in offsets:
                    if across in occupied:
                        return None
                    occupied.add(across)
                    anchor = model.faces[other].index(face)
                    offsets[other] = (across, self.positions[e] - direction * anchor)
                    pending.append(other)
                corner = model.corners[face][i]
                vertex = graph.origin[d if direction == 1 else e]
                if vertices.setdefault(corner, vertex) != vertex:
                    return None
                darts.update((d, e))
        inside = frozenset(vertices.values())
        if len(inside) != len(vertices) or any(image[f] in occupied for f in image if not model.faces[f]):
            return None
        legs = []
        for port in model.ports:
            [d] = [d for d in graph.darts[vertices[port]] if d not in darts]
            legs.append(graph.twin[d])
        if direction == -1:
            legs.reverse()
        return Placement(model, inside, tuple(legs), direction)

    def find(self, models):
        by_prefix = defaultdict(list)
        for model in models:
            by_prefix[model.key].append(model)
        used = set()
        for face, neighbors in enumerate(self.neighbors):
            if not 5 <= len(neighbors) <= 12:
                continue
            boundary = {self.graph.origin[d] for d in self.graph.boundaries[face]}
            if boundary & used:
                continue
            for disk in self.at_face(face, neighbors, by_prefix):
                neighborhood = disk.vertices | {self.graph.origin[d] for d in disk.legs}
                if not neighborhood & used:
                    yield disk
                    used.update(neighborhood)
                    break

    def at_face(self, face, neighbors, by_prefix):
        for direction in (1, -1):
            for start in range(len(neighbors)):
                key = (len(neighbors), *(self.sizes[neighbors[(start + direction * i) % len(neighbors)]]
                                         for i in range(3)))
                for length in (4, 3, 2):
                    for model in by_prefix.get(key[:length], ()):
                        disk = self.match(model, face, start, direction)
                        if disk is not None:
                            yield disk


def short_cyclic_cut(graph):
    """Find a two-cut or a cyclic noose through at most five bounded faces."""
    seen = {}
    for d, e in enumerate(graph.twin):
        if d < e:
            pair = tuple(sorted((graph.face[d], graph.face[e])))
            if pair in seen:
                return seen[pair], d
            seen[pair] = d

    def reaches(start, blocked, threshold):
        reached = {start}
        pending = [start]
        for u in pending:
            for d in graph.darts[u]:
                e = graph.twin[d]
                v = graph.origin[e]
                if min(d, e) not in blocked and v not in reached:
                    reached.add(v)
                    pending.append(v)
                    if len(reached) >= threshold:
                        return True
        return False

    for root, boundary in enumerate(graph.boundaries):
        if len(boundary) > 12:
            continue

        def walk(face, visited, darts):
            for d in graph.boundaries[face]:
                e = graph.twin[d]
                other = graph.face[e]
                size = len(darts) + 1
                cut = (*darts, min(d, e))
                if other == root and size >= 3:
                    threshold = {3: 3, 4: 4, 5: 7}[size]
                    blocked = set(cut)
                    if reaches(graph.origin[d], blocked, threshold) and reaches(graph.origin[e], blocked, threshold):
                        return cut
                elif size < 5 and other > root and other not in visited and len(graph.boundaries[other]) <= 12:
                    found = walk(other, visited | {other}, cut)
                    if found:
                        return found
            return None

        result = walk(root, {root}, ())
        if result:
            return result
    return ()


@cache
def disk_ranks(model):
    # Follow already touched vertices when possible to constrain the local enumeration.
    ordered = []
    pending = list(model.edges)
    touched = set()
    while pending:
        edge = max(pending, key=lambda e: sum(v in touched for v in e))
        pending.remove(edge)
        touched.update(edge)
        ordered.append(edge)
    direct = direct_words_edges(len(touched) - 1, model.ports, ordered)
    ranks, counts, remaining = boundary_ranks(len(model.ports), direct)
    assert not remaining, (model.name, remaining)
    return ranks, counts


@cache
def oriented_ranks(model, orientation):
    ranks, _ = disk_ranks(model)
    if orientation == -1:
        return {canonical(word[::-1]): rank for word, rank in ranks.items()}
    return ranks


def as_hole(placement):
    return Hole(placement.vertices, placement.legs,
                oriented_ranks(placement.model, placement.orientation))


def replay_disks(graph, placements):
    holes = tuple(as_hole(placement) for placement in placements)
    inside = {v for hole in holes for v in hole.vertices}
    reduced, slots = close_batch(graph, holes, inside)
    result = diamond_reduction(reduced, hexagons=True, adaptive=True, include_colors=True)
    report = {'reduced_vertices': len(reduced.darts), 'reduced_faces_left': result['core_faces']}
    if result['colored'] and holes:
        replay = Replay(graph)
        replay.active = set(range(len(graph.darts))) - inside
        for d, color in zip(slots, result['colors']):
            if d is not None:
                replay.colors[d] = color
        replay.verify(replay.active)
        ranks = [hole.rank(replay.colors) for hole in holes]
        _, rounds = restore(replay, holes)
        assert len(replay.active) == len(graph.darts)
        replay.verify(replay.active)
        assert all(color == replay.colors[e] for color, e in zip(replay.colors, graph.twin))
        report.update(initial_ranks=ranks, rounds=rounds)
    return dict(report, colored=result['colored'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('map', type=Path, nargs='?', help='a JSON map or a set of primal rotations in JSON Lines')
    parser.add_argument('--catalogue', type=Path, help='optional directory of .conf records from Inoue et al.')
    parser.add_argument('--limit', type=int, default=3)
    parser.add_argument('--max-ports', type=int, default=18, help='restrict catalogue recognition by port count')
    parser.add_argument('--certify-flat', action='store_true')
    parser.add_argument('--replay', action='store_true', help='color a single closed batch from Theta')
    args = parser.parse_args()
    if args.limit < 1 or args.max_ports < 1:
        parser.error('Expected positive limits')
    flat = double_hexagon()
    if args.certify_flat:
        ranks, counts = disk_ranks(flat)
        print(flat.name, len(ranks), counts, flush=True)
    catalogue = tuple(read_catalogue(args.catalogue)) if args.catalogue else ()
    models = tuple(model for model in (flat, *catalogue) if len(model.ports) <= args.max_ports)
    print('compiled', len(models), 'disks', flush=True)
    if args.map is not None:
        with args.map.open() as stream:
            maps = ((json.load(stream),) if args.map.suffix == '.json'
                    else (json.loads(line) for line in stream if line.strip()))
            for number, faces in enumerate(islice(maps, args.limit), 1):
                graph = PlaneMap([[edge[:2] for edge in face] if isinstance(face[0], list)
                                  else face_edges(tuple(face)) for face in faces])
                disks = tuple(RotationIndex(graph).find(models))
                report = {'map': number, 'vertices': len(graph.darts), 'disks': len(disks),
                          'by_port_count': dict(sorted(Counter(len(disk.legs) for disk in disks).items()))}
                if not disks and len(graph.darts) > 2:
                    cut = short_cyclic_cut(graph)
                    report['cut'] = [(graph.labels[graph.origin[d]], graph.labels[graph.origin[graph.twin[d]]])
                                     for d in cut]
                if args.replay:
                    report.update(replay_disks(graph, disks))
                    report['models'] = [disk.model.name for disk in disks]
                print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
