"""Splitting cuts with at most five edges in a plane cubic map, for the S12 strategy.

A cut crosses a closed curve through as many faces. It is splitting when both
sides are larger than the pieces that every map contains: a vertex, an edge, a
path of three vertices, a pentagon. Each side can then be closed with a small
piece, which gives two smaller maps.
See docs/proof/short_separating_cycles-v1.md.
"""

from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import product

from even_face_wave import WaveState, _darts, _face_successors, validate


# Least number of vertices on each side of a splitting cut, by number of edges.
SMALLEST_SIDE = {2: 2, 3: 3, 4: 4, 5: 7}


@dataclass(frozen=True)
class Closing:
    """A small piece that replaces one side of a cut.

    Numbers are the edges of the cut, in cyclic order around the side that
    stays. A join turns two of them into one edge. A corner is a new vertex with
    its three edges in the same order, and a letter is an edge between corners.
    """
    name: str
    joins: tuple = ()
    corners: tuple = ()


CLOSINGS = {
    2: (Closing('join', joins=((0, 1),)),),
    3: (Closing('vertex', corners=((0, 1, 2),)),),
    4: (Closing('joins 01 23', joins=((0, 1), (2, 3))),
        Closing('joins 12 30', joins=((1, 2), (3, 0))),
        Closing('edge 01 23', corners=((0, 1, 'x'), (2, 3, 'x'))),
        Closing('edge 12 30', corners=((1, 2, 'x'), (3, 0, 'x')))),
    # The first closing of five edges must be the pentagon.
    5: (Closing('pentagon', corners=((0, 'a', 'e'), (1, 'b', 'a'), (2, 'c', 'b'), (3, 'd', 'c'), (4, 'e', 'd'))),
        *(Closing(f'vertex {i}{(i + 1) % 5}{(i + 2) % 5}', joins=(((i + 3) % 5, (i + 4) % 5),),
                  corners=((i, (i + 1) % 5, (i + 2) % 5),)) for i in range(5)),
        *(Closing(f'path {i}{(i + 1) % 5} {(i + 2) % 5} {(i + 3) % 5}{(i + 4) % 5}',
                  corners=((i, (i + 1) % 5, 'x'), ('x', (i + 2) % 5, 'y'), ('y', (i + 3) % 5, (i + 4) % 5))) for i in range(5))),
}


def normalized(word):
    """Rename the colors of a word 1, 2 and 3 in the order in which they appear."""
    names = {}
    return tuple(names.setdefault(color, len(names) + 1) for color in word)


def seen_from_other_side(sequence):
    """List the edges of a cut in cyclic order around the other side, starting from the same one."""
    return tuple(sequence[-i % len(sequence)] for i in range(len(sequence)))


@lru_cache(maxsize=None)
def closing_words(size, closing):
    """List the normalized words of the cut edges that extend to a closing."""
    letters = sorted({item for corner in closing.corners for item in corner if isinstance(item, str)})
    words = set()
    for word in {normalized(word) for word in product((1, 2, 3), repeat=size)}:
        if all(word[i] == word[j] for i, j in closing.joins):
            for inner in product((1, 2, 3), repeat=len(letters)):
                colors = dict(zip(letters, inner))
                if all(len({colors.get(item) or word[item] for item in corner}) == 3 for corner in closing.corners):
                    words.add(word)
    return frozenset(words)


def _short_cycles(faces, face_of, size):
    """Yield the edges crossed by the closed curves through the given number of faces.

    The first face of each curve comes first in the map. For three faces or
    more, two faces must share at most one edge.
    """
    if size == 2:
        for i, face in enumerate(faces):
            crossed = defaultdict(list)
            for dart in face:
                crossed[face_of[-dart]].append(abs(dart))
            for edges in crossed.values():
                if len(edges) > 1:
                    yield edges[:2]
        return
    across = [{face_of[-dart]: abs(dart) for dart in face} for face in faces]
    for a, near in enumerate(across):
        later = [b for b in near if b > a]
        for b in later:
            if size == 3:
                for c in later:
                    if c > b and c in across[b]:
                        yield [near[b], across[b][c], near[c]]
            else:
                for last in later:
                    if last > b:
                        for c in across[b]:
                            if c > a and c != last:
                                if size == 4:
                                    if c in across[last]:
                                        yield [near[b], across[b][c], across[c][last], near[last]]
                                else:
                                    for d in across[last]:
                                        if d > a and d != b and d in across[c]:
                                            yield [near[b], across[b][c], across[c][d], across[d][last], near[last]]


def _smaller_side(ends, neighbors, cut):
    """Return the vertices of the side of a cut that a balanced visit completes first."""
    crossed = set(cut)
    sides = [{vertex} for vertex in ends[cut[0]]]
    pending = [[vertex] for vertex in ends[cut[0]]]
    while True:
        for side, waiting in zip(sides, pending):
            if not waiting:
                return side
            for other, edge in neighbors[waiting.pop()]:
                if edge not in crossed and other not in side:
                    side.add(other)
                    waiting.append(other)


def find_splitting_cut(state):
    """Return the edges and the smaller side of a splitting cut of the smallest size, or None.

    The map must have no face below five.
    """
    face_of = {dart: i for i, face in enumerate(state.g_faces) for dart in face}
    ends = {edge: (u, v) for edge, u, v in state.edges}
    neighbors = defaultdict(list)
    for edge, u, v in state.edges:
        neighbors[u].append((v, edge))
        neighbors[v].append((u, edge))
    for size, least in SMALLEST_SIDE.items():
        for cut in _short_cycles(state.g_faces, face_of, size):
            side = _smaller_side(ends, neighbors, cut)
            if min(len(side), len(neighbors) - len(side)) >= least:
                return tuple(cut), frozenset(side)
    return None


def outward_darts(state, cut, side):
    """List the darts of a cut that leave a side, in cyclic order around it."""
    darts, successors = _darts(state.edges), _face_successors(state.g_faces)
    crossed = set(cut)
    first = cut[0] if darts[cut[0]][0] in side else -cut[0]
    order, dart = [], first
    while not order or dart != first:
        order.append(dart)
        dart = successors[-dart]
        while abs(dart) not in crossed:
            dart = successors[dart]
    return tuple(order)


def close_side(state, side, outward, closing):
    """Replace the vertices outside a side by a closing.

    Corners take the names of the ends of the cut edges. Return the smaller
    state and its new edges, each with the darts whose color it carries.
    """
    darts, successors = _darts(state.edges), _face_successors(state.g_faces)
    created, replacing = [], {}

    def add(u, v, path):
        created.append(((state.next_edge_id + len(created), u, v), path))
        return created[-1][0][0]

    for i, j in closing.joins:
        edge = add(darts[outward[i]][0], darts[outward[j]][0], (outward[i], -outward[j]))
        replacing[outward[i]], replacing[outward[j]] = edge, -edge
    names = [darts[outward[next(item for item in corner if not isinstance(item, str))]][1] for corner in closing.corners]
    between = defaultdict(list)
    for vertex, corner in zip(names, closing.corners):
        for item in corner:
            if isinstance(item, str):
                between[item].append(vertex)
            else:
                replacing[outward[item]] = add(darts[outward[item]][0], vertex, (outward[item],))
    halves = {}
    for letter, (u, v) in between.items():
        edge = add(u, v, ())
        halves[letter, u], halves[letter, v] = edge, -edge
    following = {}
    for vertex, corner in zip(names, closing.corners):
        leaving = [halves[item, vertex] if isinstance(item, str) else -replacing[outward[item]] for item in corner]
        # Seen from the new vertex, the edges follow in the opposite order.
        following.update((leaving[i], leaving[i - 1]) for i in range(3))
    for dart, (u, _) in darts.items():
        if u in side:
            after = successors[-dart]
            following[replacing.get(dart, dart)] = replacing.get(after, after)

    kept = tuple(edge for edge in state.edges if edge[1] in side and edge[2] in side)
    inner = {edge for edge, _, _ in kept}
    faces = [face for face in state.g_faces if all(abs(dart) in inner for dart in face)]
    visited = {dart for face in faces for dart in face}
    for first in following:
        if first not in visited:
            face, dart = [], first
            while dart not in visited:
                visited.add(dart)
                face.append(dart)
                dart = following[-dart]
            faces.append(tuple(face))
    closed = WaveState(kept + tuple(edge for edge, _ in created), tuple(faces), None, state.next_edge_id + len(created))
    validate(closed)
    return closed, tuple(created)
