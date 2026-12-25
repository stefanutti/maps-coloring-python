"""Even-Face Wave Reduction to Theta, the structural S9 experiment."""

from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from itertools import combinations, permutations
import json
import logging
from math import isfinite
from pathlib import Path
from time import monotonic
import tracemalloc
from typing import Optional, Tuple

import networkx as nx

from ct_graph_utils import export_dot


logger = logging.getLogger(__name__)
PROGRESS_INTERVAL = 5
THETA_REACHED = 'THETA_REACHED'
WAVE_ENDED_F2 = 'WAVE_ENDED_F2'


class InvalidMove(ValueError):
    """The proposed embedding or operation violates a reduction invariant."""


@dataclass(frozen=True)
class WaveState:
    # Each face is an oriented cycle of signed edge IDs. The negative ID
    # denotes the reverse dart, even when several edges share endpoints.
    edges: tuple
    g_faces: Tuple[Tuple[int, ...], ...]
    wave: Optional[int] = None
    next_edge_id: int = 1

    @classmethod
    def from_faces(cls, g_faces):
        occurrences = {}
        boundaries = [[0] * len(face) for face in g_faces]
        for face_index, face in enumerate(g_faces):
            for position, (u, v) in enumerate(face):
                if u == v:
                    raise InvalidMove('loop')
                key = frozenset((u, v))
                origin, target, forward, reverse = occurrences.setdefault(key, (u, v, [], []))
                slots = forward if (u, v) == (origin, target) else reverse
                slots.append((face_index, position))

        edges = []
        for u, v, forward, reverse in occurrences.values():
            if len(forward) != len(reverse) or len(forward) > 3:
                raise InvalidMove('unpaired_face_darts')
            # In a bridgeless cubic embedding a pair of opposite darts
            # belongs to distinct faces. The digon fixes the pairing of
            # two parallel edges, and either cyclic pairing works at Theta.
            pairing = next((order for order in permutations(reverse)
                            if all(i != j for (i, _), (j, _) in zip(forward, order))), None)
            if pairing is None:
                raise InvalidMove('unpaired_face_darts')
            for (i, a), (j, b) in zip(forward, pairing):
                edge_id = len(edges) + 1
                edges.append((edge_id, u, v))
                boundaries[i][a] = edge_id
                boundaries[j][b] = -edge_id
        state = cls(tuple(edges), tuple(map(tuple, boundaries)), next_edge_id=len(edges) + 1)
        validate(state)
        return state

    def graph(self, colors=None):
        graph = nx.MultiGraph()
        graph.add_edges_from((u, v, edge_id) for edge_id, u, v in self.edges)
        if colors is not None:
            for edge_id, u, v in self.edges:
                graph[u][v][edge_id]['color'] = colors[edge_id]
        return graph

    def colored_faces(self, colors):
        darts = _darts(self.edges)
        return [[(*darts[dart], colors[abs(dart)]) for dart in face] for face in self.g_faces]

    @property
    def vertex_count(self):
        return 2 * len(self.edges) // 3

    @property
    def is_theta(self):
        # A validated loop-free cubic state with two vertices is Theta.
        return len(self.edges) == 3


CHECKS = ('connected', 'cubic', 'planar_embedding', 'bridge_free', 'loop_free',
          'paired_darts', 'faces_recomputed', 'even_wave', 'unambiguous_wave',
          'degree_sum', 'euler_characteristic', 'face_length_sum', 'vertices_decreased')


def _darts(edges):
    result = {}
    for edge_id, u, v in edges:
        result[edge_id] = (u, v)
        result[-edge_id] = (v, u)
    return result


def _face_successors(faces):
    return {dart: face[(i + 1) % len(face)] for face in faces for i, dart in enumerate(face)}


def _adjacency(edges):
    adjacency = defaultdict(list)
    for edge_id, u, v in edges:
        adjacency[u].append((v, edge_id))
        adjacency[v].append((u, edge_id))
    return adjacency


def _topology(adjacency):
    """Return connectivity and bridge presence in one iterative low-link pass."""
    root = next(iter(adjacency))
    discovered = {root: 0}
    low = {root: 0}
    stack = [(root, None, iter(adjacency[root]))]
    bridge = False
    while stack:
        vertex, parent_edge, neighbors = stack[-1]
        item = next(neighbors, None)
        if item is None:
            stack.pop()
            if stack:
                parent = stack[-1][0]
                if low[vertex] > discovered[parent]:
                    bridge = True
                if low[vertex] < low[parent]:
                    low[parent] = low[vertex]
        else:
            neighbor, edge_id = item
            previous = discovered.get(neighbor)
            if previous is None:
                discovered[neighbor] = low[neighbor] = len(discovered)
                stack.append((neighbor, edge_id, iter(adjacency[neighbor])))
            elif edge_id != parent_edge and previous < low[vertex]:
                low[vertex] = previous
    return len(discovered) == len(adjacency), bridge


class _FaceAdjacency:
    """Incidences in the plane dual of one validated state."""

    def __init__(self, faces):
        self.face_of = {dart: i for i, face in enumerate(faces) for dart in face}
        self.shared = Counter(self.pair(dart) for dart in self.face_of if dart > 0)

    def pair(self, dart):
        return tuple(sorted((self.face_of[dart], self.face_of[-dart])))

    def rejection(self, edges):
        first = self.pair(edges[0])
        if len(edges) == 1:
            return 'cut_creates_bridge' if self.shared[first] > 1 else None
        second = self.pair(edges[1])
        # A dual digon gives a two-edge cut. A dual triangle through
        # both selected edges gives a three-edge cut with one survivor.
        if first == second:
            return 'cut_disconnects'
        if self.shared[first] > 1 or self.shared[second] > 1:
            return 'cut_creates_bridge'
        outer_faces = tuple(sorted(set(first).symmetric_difference(second)))
        if outer_faces in self.shared:
            return 'cut_creates_bridge'
        return None


def validate(state):
    """Check the graph and its oriented sphere embedding."""
    adjacency = _adjacency(state.edges)
    if not adjacency:
        raise InvalidMove('disconnected')
    if any(u == v for _, u, v in state.edges):
        raise InvalidMove('loop')
    if any(len(neighbors) != 3 for neighbors in adjacency.values()) or 3 * len(adjacency) != 2 * len(state.edges):
        raise InvalidMove('non_cubic')
    connected, bridge = _topology(adjacency)
    if not connected:
        raise InvalidMove('disconnected')
    if bridge:
        raise InvalidMove('bridge')
    _validate_embedding(state, len(adjacency))


def _validate_embedding(state, vertex_count):
    edge_count = len(state.edges)
    if 3 * vertex_count != 2 * edge_count:
        raise InvalidMove('non_cubic')
    darts = _darts(state.edges)
    successors = _face_successors(state.g_faces)
    if (len(darts) != 2 * edge_count or any(edge_id <= 0 for edge_id, _, _ in state.edges)
            or successors.keys() != darts.keys() or sum(map(len, state.g_faces)) != 2 * edge_count):
        raise InvalidMove('unpaired_face_darts')
    if vertex_count - edge_count + len(state.g_faces) != 2:
        raise InvalidMove('euler_characteristic')
    for face in state.g_faces:
        if len(face) < 2:
            raise InvalidMove('invalid_face_boundary')
        for dart in face:
            if darts[dart][1] != darts[successors[dart]][0]:
                raise InvalidMove('invalid_face_boundary')
    # Opposite oriented darts and a single rotation at each vertex give
    # an orientable cellular embedding. Euler characteristic 2 gives the sphere.
    for dart in darts:
        second = successors[-dart]
        third = successors[-second]
        if second == dart or third == dart or third == second or successors[-third] != dart:
            raise InvalidMove('invalid_vertex_rotation')
    if state.wave is not None and (not 0 <= state.wave < len(state.g_faces)
                                   or len(state.g_faces[state.wave]) % 2):
        raise InvalidMove('invalid_wave')


@dataclass(frozen=True)
class Candidate:
    kind: str
    darts: Tuple[int, ...]
    face: int


@dataclass(frozen=True)
class Move:
    kind: str
    face: int
    selected: Tuple[int, ...]
    vertices: tuple
    removed_edges: tuple
    created: tuple
    before: WaveState
    after: WaveState
    restart: bool

    checks = CHECKS

    @property
    def event(self):
        return WAVE_ENDED_F2 if self.restart else None

    # The next properties are plain fields in the moves of S11 and S12, which do not keep whole states.
    @property
    def vertices_left(self):
        return self.after.vertex_count

    @property
    def next_edge_id(self):
        return self.after.next_edge_id

    @property
    def wave_after(self):
        return self.after.wave

    @property
    def wave_length(self):
        return 0 if self.after.wave is None else len(self.after.g_faces[self.after.wave])

    @property
    def face_changes(self):
        """List the removed and the added faces with their positions."""
        return face_changes(self.before.g_faces, self.after.g_faces)

    def undo(self, current):
        if current != self.after:
            raise ValueError('Undo requires the exact result of this move')
        return self.before


def _digon_faces(faces):
    return [i for i, face in enumerate(faces) if len(face) == 2]


def _candidates(state, adjacency=None, *, digons=None, filtered=None, deadline=None):
    faces = state.g_faces
    if digons is None:
        digons = _digon_faces(faces)
    if digons:
        for i in sorted(digons, key=lambda position: position != state.wave):
            yield Candidate('digon', (faces[i][0],), i)
        return

    if adjacency is None:
        adjacency = _FaceAdjacency(faces)
    face_of = adjacency.face_of
    if state.wave is None:
        for edge_id, _, _ in state.edges:
            front, back = face_of[edge_id], face_of[-edge_id]
            if front != back and len(faces[front]) % 2 == len(faces[back]) % 2:
                yield Candidate('start', (edge_id,), front)
        return

    wave_face = state.wave
    wave = faces[wave_face]
    odd = []
    for position, dart in enumerate(wave):
        neighbor = face_of[-dart]
        pair = (neighbor, wave_face) if neighbor < wave_face else (wave_face, neighbor)
        if len(faces[neighbor]) % 2 == 0:
            if filtered is not None and adjacency.shared[pair] > 1:
                if deadline is not None and monotonic() >= deadline:
                    return
                # This same dual digon would reject the candidate in _try_move.
                filtered['cut_creates_bridge'] += 1
            else:
                yield Candidate('single', (dart,), wave_face)
        elif adjacency.shared[pair] == 1:
            odd.append((position, dart))
    # Each retained neighbour occurs once. A rejected nonincident pair
    # then corresponds to a distinct adjacency of these dual vertices.
    for (i, first), (j, second) in combinations(odd, 2):
        if j - i not in (1, len(wave) - 1):
            yield Candidate('double', (first, second), wave_face)


def _merged_faces(state, selected):
    deleted = {dart for edge in selected for dart in (edge, -edge)}
    affected = {i for i, face in enumerate(state.g_faces) if not deleted.isdisjoint(face)}
    successors = _face_successors(face for i, face in enumerate(state.g_faces) if i in affected)
    for edge in selected:
        successors[edge], successors[-edge] = successors[-edge], successors[edge]
    visited = set(deleted)
    faces = []
    for i, original in enumerate(state.g_faces):
        if i not in affected:
            faces.append(original)
            continue
        for first in original:
            if first not in visited:
                face = []
                dart = first
                while dart not in visited:
                    face.append(dart)
                    visited.add(dart)
                    dart = successors[dart]
                    while dart in deleted:
                        dart = successors[dart]
                if dart != first:
                    raise InvalidMove('invalid_face_splice')
                faces.append(tuple(face))
    return faces


def _suppress(edges, removed, next_edge_id):
    kept, affected = [], []
    for edge in edges:
        target = affected if edge[1] in removed or edge[2] in removed else kept
        target.append(edge)
    darts = _darts(affected)
    outgoing = defaultdict(list)
    for dart, (u, _) in darts.items():
        outgoing[u].append(dart)
    projection = {}
    created = []
    for first, (u, v) in darts.items():
        if first in projection or u in removed or v not in removed:
            continue
        path = [first]
        while v in removed:
            exits = [dart for dart in outgoing[v] if dart != -path[-1]]
            if len(exits) != 1 or exits[0] in path:
                raise InvalidMove('invalid_suppression_path')
            path.append(exits[0])
            v = darts[path[-1]][1]
        if u == v:
            raise InvalidMove('loop')
        edge_id = next_edge_id + len(created)
        created.append(((edge_id, u, v), tuple(path)))
        for dart in path:
            projection[dart] = edge_id
            projection[-dart] = -edge_id
    if projection.keys() != darts.keys():
        raise InvalidMove('incomplete_suppression')
    return tuple(kept), tuple(created), projection


def _try_move(state, candidate, wave_mode, *, adjacency=None):
    selected = tuple(abs(dart) for dart in candidate.darts)
    digon = candidate.kind == 'digon'
    restart = digon and state.wave == candidate.face
    if restart and wave_mode == 'strict_wave':
        raise InvalidMove('wave_eliminated')
    if not digon:
        if adjacency is None:
            adjacency = _FaceAdjacency(state.g_faces)
        reason = adjacency.rejection(selected)
        if reason is not None:
            raise InvalidMove(reason)

    selected_records, residual = [], []
    for edge in state.edges:
        (selected_records if edge[0] in selected else residual).append(edge)
    endpoints = _darts(selected_records)
    removed_vertices = tuple(vertex for dart in candidate.darts for vertex in endpoints[dart])
    removed = set(removed_vertices)
    if len(removed) != 2 * len(selected) or state.vertex_count - len(removed) < 2:
        raise InvalidMove('invalid_suppressed_vertices')
    faces = _merged_faces(state, selected)
    wave_source = candidate.face if candidate.kind == 'start' else state.wave
    wave = None
    if wave_source is not None and not restart:
        markers = {dart for dart in state.g_faces[wave_source] if abs(dart) not in selected}
        matches = [i for i, face in enumerate(faces) if markers.intersection(face)]
        if len(matches) != 1 or not markers.issubset(faces[matches[0]]):
            raise InvalidMove('ambiguous_wave')
        wave = matches[0]

    kept, created, projection = _suppress(residual, removed, state.next_edge_id)
    new_boundaries = []
    changed_darts = projection.keys()
    for face in faces:
        if changed_darts.isdisjoint(face):
            new_boundaries.append(face)
        else:
            projected = [projection.get(dart, dart) for dart in face]
            new_boundaries.append(tuple(dart for i, dart in enumerate(projected) if dart != projected[i - 1]))
    after = WaveState(kept + tuple(edge for edge, _ in created), tuple(new_boundaries),
                      wave, state.next_edge_id + len(created))
    # Each suppressed path replaces exactly one incident edge at each
    # surviving endpoint. This preserves cubicity there and carries the
    # connectivity and bridge checks from the unsuppressed graph.
    _validate_embedding(after, state.vertex_count - len(removed))
    removed_ids = {*selected, *(abs(dart) for dart in projection)}
    removed_edges = tuple(edge for edge in state.edges if edge[0] in removed_ids)
    return Move(candidate.kind, candidate.face, selected, removed_vertices, removed_edges, created, state, after, restart)


@dataclass(frozen=True)
class Result:
    status: str
    reason: str
    mode: str
    initial: WaveState
    final: WaveState
    moves: tuple
    rejected: tuple
    filtered_rejections: tuple = ()

    @property
    def event(self):
        return THETA_REACHED if self.status == 'SUCCESS' else None

    def _wave_restart_moves(self):
        starts = (move for move in self.moves if move.kind == 'start' and move.vertices_left > 2)
        next(starts, None)  # Skip the initial wave.
        return starts

    @property
    def wave_restarts(self):
        return sum(1 for _ in self._wave_restart_moves())

    @property
    def first_wave_restart_vertices(self):
        restart = next(self._wave_restart_moves(), None)
        return restart.vertices_left if restart is not None else None

    @property
    def first_wave_f2_vertices(self):
        """Return the vertex count when the wave first reaches a digon."""
        wave = self.initial.wave
        for move in self.moves:
            # At Theta, count a digon only if a wave was already active.
            if move.wave_length == 2 and (move.vertices_left > 2 or wave is not None):
                return move.vertices_left
            wave = move.wave_after
        return None


def reduce_to_theta(g_faces, *, wave_mode='restart_wave', max_states=None, max_seconds=None, max_memory_mb=None,
                    full_rejections=False):
    """Follow a single deterministic sequence and keep its reversible trace."""
    if wave_mode not in ('restart_wave', 'strict_wave'):
        raise ValueError('Invalid wave mode')
    if any(limit is not None and (not isfinite(limit) or limit <= 0)
           for limit in (max_states, max_seconds, max_memory_mb)):
        raise ValueError('S9 limits must be positive and finite')
    start = monotonic()
    deadline = start + max_seconds if max_seconds is not None else None
    measuring = max_memory_mb is not None
    owns_tracing = measuring and not tracemalloc.is_tracing()
    if owns_tracing:
        tracemalloc.start()
    baseline = tracemalloc.get_traced_memory()[0] if measuring else 0

    def limit_reason():
        if deadline is not None and monotonic() >= deadline:
            return 'time_limit'
        if measuring and tracemalloc.get_traced_memory()[0] - baseline >= max_memory_mb * 1024 ** 2:
            return 'memory_limit'
        return None

    try:
        initial = state = WaveState.from_faces(g_faces)
        moves, rejected, filtered_rejections = [], [], []
        filtered_total = 0
        status, reason = 'STALLED', 'no_admissible_move'
        last_progress = start
        while not state.is_theta:
            if max_states is not None and len(moves) + 1 >= max_states:
                status, reason = 'UNKNOWN', 'state_limit'
                break
            move = None
            reason = 'no_admissible_move'
            digons = _digon_faces(state.g_faces)
            adjacency = None if digons else _FaceAdjacency(state.g_faces)
            filtered = Counter() if not full_rejections and not digons and state.wave is not None else None
            for candidate in _candidates(state, adjacency, digons=digons, filtered=filtered, deadline=deadline):
                now = monotonic()
                if now - last_progress >= PROGRESS_INTERVAL:
                    filtered_here = sum(filtered.values()) if filtered is not None else 0
                    logger.info('S9 progress: %s moves, %s/%s vertices remaining, %s rejected (%.1fs)',
                                len(moves), state.vertex_count, initial.vertex_count,
                                len(rejected) + filtered_total + filtered_here, now - start)
                    last_progress = now
                if limit_reason() is not None:
                    break
                try:
                    move = _try_move(state, candidate, wave_mode, adjacency=adjacency)
                except InvalidMove as error:
                    reason = str(error)
                    rejected.append((len(moves), candidate, reason))
                else:
                    break
            if filtered:
                filtered_rejections.extend((len(moves), code, count) for code, count in filtered.items())
                filtered_total += sum(filtered.values())
            limited = limit_reason()
            if limited is not None:
                status, reason = 'UNKNOWN', limited
                break
            if move is None:
                if wave_mode == 'strict_wave' and state.wave is not None and len(state.g_faces[state.wave]) == 2:
                    reason = 'wave_eliminated'
                break
            moves.append(move)
            state = move.after
            if move.event is not None:
                logger.info('S9 %s at move %s (%s vertices remain)', move.event, len(moves), state.vertex_count)
        if state.is_theta:
            status, reason = 'SUCCESS', 'theta'
        return Result(status, reason, wave_mode, initial, state, tuple(moves), tuple(rejected),
                      tuple(filtered_rejections))
    finally:
        if owns_tracing:
            tracemalloc.stop()


def face_changes(before, after):
    before_set, after_set = set(before), set(after)
    if [face for face in before if face in after_set] != [face for face in after if face in before_set]:
        return list(enumerate(before)), list(enumerate(after))
    return ([item for item in enumerate(before) if item[1] not in after_set],
            [item for item in enumerate(after) if item[1] not in before_set])


def write_trace(result, prefix, reconstruction, *, colored_outputs=()):
    """Export the reduced multigraph and the structural trace for offline inspection."""
    graph = result.final.graph()
    if result.final.wave is not None:
        wave_edges = {abs(dart) for dart in result.final.g_faces[result.final.wave]}
        for _, _, key, data in graph.edges(keys=True, data=True):
            if key in wave_edges:
                data['color'] = 'blue'
    export_dot(graph, f'{prefix}.reduced.dot')

    events = [{'step': step, 'kind': candidate.kind, 'face': candidate.face,
               'edges': tuple(map(abs, candidate.darts)), 'reason': reason}
              for step, candidate, reason in result.rejected]
    filtered_events = [{'step': step, 'kind': 'single', 'reason': reason, 'count': count}
                       for step, reason, count in result.filtered_rejections]
    rejected_by_reason = Counter(event['reason'] for event in events)
    for event in filtered_events:
        rejected_by_reason[event['reason']] += event['count']
    moves = []
    for i, move in enumerate(result.moves):
        removed_faces, added_faces = move.face_changes
        moves.append({'step': i, 'kind': move.kind, 'face': move.face, 'edges': move.selected,
                      'vertices': move.vertices, 'removed_edges': move.removed_edges,
                      'created_edges': move.created, 'removed_faces': removed_faces, 'added_faces': added_faces,
                      'wave_after': move.wave_after, 'next_edge_id': move.next_edge_id,
                      'restart': move.restart, 'event': move.event, 'checks': move.checks})
    initial_positions = nx.planar_layout(nx.Graph(result.initial.graph()))
    initial_darts = _darts(result.initial.edges)
    report = {
        'algorithm': 'Even-Face Wave Reduction to Theta', 'status': result.status, 'event': result.event,
        'reason': result.reason, 'wave_mode': result.mode, 'wave_restarts': result.wave_restarts,
        'reconstruction': reconstruction['status'],
        'reconstruction_details': {key: value for key, value in reconstruction.items() if key != 'status'},
        'colored_outputs': colored_outputs,
        'initial_vertices': result.initial.vertex_count, 'reduced_vertices': result.final.vertex_count,
        'input_faces': [[initial_darts[dart] for dart in face] for face in result.initial.g_faces],
        'trace_version': 2,
        'initial_state': {'edges': result.initial.edges, 'faces': result.initial.g_faces,
                          'wave': result.initial.wave, 'next_edge_id': result.initial.next_edge_id},
        'moves': moves, 'rejected': events, 'filtered_rejections': filtered_events,
        'rejected_count': sum(rejected_by_reason.values()), 'rejected_by_reason': rejected_by_reason,
        'positions': [[node, *map(float, xy)] for node, xy in initial_positions.items()],
    }
    report_text = json.dumps(report, ensure_ascii=False, separators=(',', ':'))
    Path(f'{prefix}.report.json').write_text(report_text + '\n', encoding='utf-8')
    with open(f'{prefix}.trace.csv', 'w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(('step', 'outcome', 'kind', 'face', 'edges', 'reason', 'details'))
        rows = [(move['step'], 'accepted', move) for move in moves]
        rows.extend((event['step'], 'rejected', event) for event in events)
        rows.extend((event['step'], 'rejected_summary', event) for event in filtered_events)
        for step, outcome, event in sorted(rows, key=lambda row: (row[0], row[1] == 'accepted')):
            writer.writerow((step + 1, outcome, event['kind'], event.get('face'), json.dumps(event.get('edges', [])),
                             event.get('reason', ''), json.dumps(event, ensure_ascii=False)))
    viewer = Path(__file__).with_name('even_face_wave_viewer.html').read_text(encoding='utf-8')
    embedded = report_text.replace('<', '\\u003c')
    Path(f'{prefix}.trace.html').write_text(viewer.replace('<!-- TRACE_DATA -->', embedded, 1), encoding='utf-8')
