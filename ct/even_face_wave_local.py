"""A plane cubic map that changes in place, for the S11 and S12 strategies.

A merger deletes one edge and changes at most four faces. LocalMap updates only
those faces and what is derived from them, so the cost of a merger depends on
their length and not on the size of the map. S9 and S10 build a new WaveState
instead, which reads the whole map at every step. The states, the mergers and
the exported traces of the two representations are the same.
See docs/algorithm.md.
"""

from dataclasses import dataclass
import heapq
from typing import Optional

from even_face_wave import WAVE_ENDED_F2, InvalidMove, WaveState, _darts, _FaceAdjacency, _suppress


# The other properties of the map follow from the update itself, and the tests check them on whole states.
CHECKS = ('bridge_free', 'loop_free', 'even_wave')


@dataclass(frozen=True)
class LocalMove:
    """One step of a trace, with the faces that it changes instead of the two whole states."""
    kind: str
    face: int
    selected: tuple
    vertices: tuple
    removed_edges: tuple
    created: tuple
    # The removed faces with their positions before the step, then the added ones with those after it.
    face_changes: tuple
    restart: bool
    vertices_left: int
    next_edge_id: int
    # The position of the wave after the step and its length, which is zero without a wave.
    wave_after: Optional[int] = None
    wave_length: int = 0
    checks = CHECKS

    @property
    def event(self):
        return WAVE_ENDED_F2 if self.restart else None

    @property
    def boundary(self):
        """Return the face from which the edge was deleted."""
        return dict(self.face_changes[0])[self.face]


def replay(initial, moves):
    """Yield the state before the first step of a trace and after each step."""
    edges, faces = {edge[0]: edge for edge in initial.edges}, list(initial.g_faces)
    yield initial
    for move in moves:
        removed, added = move.face_changes
        for edge, _, _ in move.removed_edges:
            del edges[edge]
        edges.update((edge[0], edge) for edge, _ in move.created)
        for position, _ in reversed(removed):
            del faces[position]
        for position, face in added:
            faces.insert(position, face)
        yield WaveState(tuple(edges.values()), tuple(faces), move.wave_after, move.next_edge_id)


class _Positions:
    """The positions of the faces still in the map, in a binary indexed tree."""

    def __init__(self, size):
        self.tree = [i & -i for i in range(size + 1)]

    def __getitem__(self, place):
        """Count the faces before a place."""
        total = 0
        while place:
            total += self.tree[place]
            place &= place - 1
        return total

    def remove(self, place):
        place += 1
        while place < len(self.tree):
            self.tree[place] -= 1
            place += place & -place


def _shortened(face, path, edge):
    """Replace consecutive darts of a cyclic face by one dart."""
    start = face.index(path[0])
    end = start + len(path)
    if end <= len(face):
        return face[:start] + (edge,) + face[end:]
    return face[end - len(face):start] + (edge,)


class LocalMap:
    """The current map of a reduction.

    Faces have fixed numbers here. The merged face keeps the number of the
    longer one, so that few darts change face. It takes the place of the one
    that comes first in the map, as in a WaveState.
    """

    def __init__(self, state, rank_of):
        self.darts = _darts(state.edges)
        self.g_faces = list(state.g_faces)
        self.adjacency = _FaceAdjacency(state.g_faces)
        self.wave = state.wave
        self.next_edge_id = state.next_edge_id
        self.face_count = len(state.g_faces)
        self.places = list(range(self.face_count))
        self.positions = _Positions(self.face_count)
        self.rank_of = rank_of
        # The numbers of the faces, in the order in which they entered the map or changed.
        self.changed = list(range(self.face_count))
        self.small = []
        for index in range(self.face_count):
            self._list_small_face(index)

    @property
    def vertices_left(self):
        return 2 * self.face_count - 4

    def rank(self, dart):
        # Vertices keep their names through every merger.
        u, v = self.darts[dart]
        return self.rank_of[u], self.rank_of[v]

    def position(self, index):
        return self.positions[self.places[index]]

    def state(self):
        """Build the whole state. This is the only operation that reads the whole map."""
        order = sorted((place, index) for index, place in enumerate(self.places) if place is not None)
        return WaveState(tuple((edge, *ends) for edge, ends in sorted(self.darts.items()) if edge > 0),
                         tuple(self.g_faces[index] for _, index in order),
                         None if self.wave is None else self.position(self.wave), self.next_edge_id)

    def _list_small_face(self, index):
        face = self.g_faces[index]
        if len(face) < 5:
            heapq.heappush(self.small, (len(face), min(map(self.rank, face)), self.places[index], index, face))

    def smallest_face(self):
        """Return the number of the shortest face below five, or None. Ties follow the ranks of the vertices."""
        while self.small and self.small[0][-1] is not self.g_faces[self.small[0][-2]]:
            # This face has changed since it was listed.
            heapq.heappop(self.small)
        return self.small[0][-2] if self.small else None

    def merge(self, kind, dart):
        """Delete the edge of a dart and record the step as a move on the face of the dart."""
        adjacency, faces, face_of = self.adjacency, self.g_faces, self.adjacency.face_of
        index, neighbor = face_of[dart], face_of[-dart]
        restart = kind == 'digon' and self.wave == index
        if kind != 'digon':
            reason = adjacency.rejection((abs(dart),))
            if reason is not None:
                raise InvalidMove(reason)
        ends = self.darts[dart]
        around = {abs(faces[i][(faces[i].index(d) + step) % len(faces[i])])
                  for i, d in ((index, dart), (neighbor, -dart)) for step in (1, -1)}
        # Edge numbers follow the order of the edges in a WaveState.
        _, created, _ = _suppress([(edge, *self.darts[edge]) for edge in sorted(around)], set(ends), self.next_edge_id)
        removed_ids = sorted({abs(dart), *(abs(d) for _, path in created for d in path)})
        removed_edges = tuple((edge, *self.darts[edge]) for edge in removed_ids)

        sides = {face_of[d] for _, path in created for d in (path[0], -path[0])} - {index, neighbor}
        position = self.position(index)
        removed_faces = tuple(sorted((self.position(i), faces[i]) for i in {index, neighbor, *sides}))
        kept, gone = (index, neighbor) if len(faces[index]) > len(faces[neighbor]) else (neighbor, index)
        merged = self._joined(dart if self.places[index] < self.places[neighbor] else -dart)
        self._move_darts(gone, kept, abs(dart))
        if restart:
            self.wave = None
        elif kind == 'start' or self.wave in (index, neighbor):
            self.wave = kept
        self._free_place(gone, kept)
        faces[kept], faces[gone] = merged, None
        for record, path in created:
            self._replace_path(record, path)
        self.face_count -= 1
        self.next_edge_id += len(created)
        for edge in removed_ids:
            for d in (edge, -edge):
                del self.darts[d], face_of[d]

        changed = {kept, *sides}
        if any(len(faces[i]) < 2 for i in changed):
            raise InvalidMove('invalid_face_boundary')
        if self.wave is not None and len(faces[self.wave]) % 2:
            raise InvalidMove('invalid_wave')
        for i in changed:
            self._list_small_face(i)
        self.changed.extend(changed)
        added_faces = tuple(sorted((self.position(i), faces[i]) for i in changed))
        wave = () if self.wave is None else (self.position(self.wave), len(faces[self.wave]))
        return LocalMove(kind, position, (abs(dart),), ends, removed_edges, created, (removed_faces, added_faces),
                         restart, self.vertices_left, self.next_edge_id, *wave)

    def _joined(self, dart):
        """Join the boundaries of two faces without their common edge, starting from the face of the dart."""
        first, second = (self.g_faces[self.adjacency.face_of[d]] for d in (dart, -dart))
        i, j = first.index(dart), second.index(-dart)
        crossed = second[j + 1:] + second[:j]
        return first[:i] + crossed + first[i + 1:] if i else first[1:] + crossed

    def _move_darts(self, gone, kept, deleted):
        """Give the darts of a face to another one and update the pairs of faces with a common edge."""
        face_of = self.adjacency.face_of
        self._count(gone, kept, -1)
        for dart in self.g_faces[gone]:
            if abs(dart) != deleted:
                self._count(gone, face_of[-dart], -1)
                self._count(kept, face_of[-dart], 1)
            face_of[dart] = kept

    def _count(self, first, second, change):
        shared, pair = self.adjacency.shared, (min(first, second), max(first, second))
        shared[pair] += change
        if not shared[pair]:
            del shared[pair]

    def _free_place(self, gone, kept):
        first, last = sorted((self.places[gone], self.places[kept]))
        self.places[kept], self.places[gone] = first, None
        self.positions.remove(last)

    def _replace_path(self, record, path):
        """Replace a path through suppressed vertices by one edge, on both sides."""
        edge, u, v = record
        face_of = self.adjacency.face_of
        self.darts[edge], self.darts[-edge] = (u, v), (v, u)
        for d, line in ((edge, path), (-edge, tuple(-dart for dart in reversed(path)))):
            index = face_of[d] = face_of[line[0]]
            self.g_faces[index] = _shortened(self.g_faces[index], line, d)
        self._count(face_of[edge], face_of[-edge], 1 - len(path))
