"""Verify a spherical cubic map that avoids the current primal catalogue."""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path

from primal_fullerene_replay import face_edges
from rooted_theta_ears import PlaneMap


WITNESS = Path(__file__).with_name("data") / "primal_catalogue_obstruction_1801.json"
PIVOTS = (21, 0)


def reachable(graph, start, removed):
    vertices = [start]
    seen = {start}
    for u in vertices:
        for dart in graph.darts[u]:
            twin = graph.twin[dart]
            v = graph.origin[twin]
            if v not in seen and min(dart, twin) not in removed:
                seen.add(v)
                vertices.append(v)
    return seen


def short_nooses(graph, facing, crossed):
    """Record the smaller side over all simple closed curves of 3–5 crossings."""
    count = Counter()
    order = len(graph.darts)
    pentagons = {frozenset(graph.origin[d] for d in ring)
                 for ring in graph.boundaries if len(ring) == 5}

    def visit(path):
        first = path[0]
        length = len(path)
        for next_face in facing[path[-1]]:
            if next_face == first and length >= 3 and path[1] < path[-1]:
                cut = {crossed[a, b] for a, b in zip(path, path[1:] + path[:1])}
                dart = next(iter(cut))
                left = reachable(graph, graph.origin[dart], cut)
                right = reachable(graph, graph.origin[graph.twin[dart]], cut)
                assert left.isdisjoint(right) and len(left) + len(right) == order
                smaller = min((left, right), key=len)
                assert len(smaller) == length - 2 or (length == 5 and
                                                       frozenset(smaller) in pentagons)
                count[length, len(smaller)] += 1
            if length < 5 and next_face > first and next_face not in path:
                visit(path + (next_face,))

    for f in range(len(facing)):
        visit((f,))
    return count


def verify_map(faces, expected_profile):
    assert all(len(set(ring)) == len(ring) for ring in faces)
    graph = PlaneMap([face_edges(ring) for ring in faces])
    order = len(graph.darts)
    edges = len(graph.twin) // 2
    assert len({(graph.origin[d], graph.origin[t]) for d, t in enumerate(graph.twin)}) == 2 * edges
    assert len(reachable(graph, 0, ())) == order
    assert order - edges + len(faces) == 2
    neighbors = [{graph.origin[graph.twin[d]] for d in darts} for darts in graph.darts]
    assert all(not neighbors[u] & neighbors[v] for u, row in enumerate(neighbors) for v in row)
    assert all(len(left & right) <= 1 for left, right in combinations(neighbors, 2))

    facing = [tuple(graph.face[graph.twin[d]] for d in ring) for ring in graph.boundaries]
    sizes = list(map(len, graph.boundaries))
    profile = Counter(sizes)
    assert profile == expected_profile
    assert all(sum(sizes[f] >= 7 for f in ring) >= 2 for ring in facing)

    crossed = {(graph.face[d], graph.face[t]): min(d, t) for d, t in enumerate(graph.twin)}
    assert len(crossed) == 2 * edges and all(a != b for a, b in crossed)
    for d, t in enumerate(graph.twin):
        if d < t:
            around = (d, t, graph.rotation[graph.rotation[d]], graph.rotation[graph.rotation[t]])
            assert len({graph.face[e] for e in around}) == 4
            assert any(sizes[graph.face[e]] >= 7 for e in around)

    nooses = short_nooses(graph, facing, crossed)
    assert nooses == {(3, 1): order, (4, 2): edges, (5, 3): 2 * edges, (5, 5): profile[5]}
    print(f"Vertices {order}, edges {edges}, faces {len(faces)}")
    print("Faces by size", dict(sorted(profile.items())))
    print("Simple nooses by crossings and smaller side", dict(sorted(nooses.items())))
    print("Every face touches at least two large faces. Every edge has a large face around it.")
    return facing


def sector_paths(faces, facing, pivot):
    paths = []
    rim = set(faces[pivot])
    for (u, v), sector in zip(face_edges(faces[pivot]), facing[pivot]):
        ring = faces[sector]
        start = ring.index(v)
        rotated = ring[start:] + ring[:start]
        assert rotated[1] == u and set(rotated) & rim == {u, v}
        paths.append(rotated[2:])

    ports = [path[0] for path in paths]
    assert len(set(ports)) == len(ports) == 7
    assert [path[-1] for path in paths] == ports[1:] + ports[:1]
    return paths


def double_witness(faces, facing):
    left, right = PIVOTS
    near_left = {left}
    for _ in range(5):
        near_left |= {f for a in near_left for f in facing[a]}
    assert right not in near_left and any(right in facing[f] for f in near_left)

    offset = len({v for ring in faces for v in ring})
    shifted = [[v + offset for v in ring] for ring in faces]
    left_paths = sector_paths(faces, facing, left)
    right_paths = sector_paths(shifted, facing, right)
    seam = [path + right_paths[-i % 7] for i, path in enumerate(left_paths)]
    assert all(len(ring) >= 7 for ring in seam)

    removed_left = {left, *facing[left]}
    removed_right = {right, *facing[right]}
    outside_left = [ring for f, ring in enumerate(faces) if f not in removed_left]
    outside_right = [ring for f, ring in enumerate(shifted) if f not in removed_right]
    return outside_left + outside_right + seam


def main():
    faces = json.loads(WITNESS.read_text())
    assert {v for ring in faces for v in ring} == set(range(180))
    facing = verify_map(faces, {5: 57, 7: 25, 8: 10})
    verify_map(double_witness(faces, facing), {5: 108, 7: 43, 8: 20, 9: 3, 10: 1})


if __name__ == "__main__":
    main()
