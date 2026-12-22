"""Tait-coloring inverses for the even-face wave reduction."""

from dataclasses import replace

from ct_graph_utils import VALID_COLORS, is_well_colored
from even_face_wave import Candidate, _adjacency, _try_move


def restore_digon_colors(move, colors):
    """Extend a proper coloring in place across an accepted digon reduction."""
    if move.kind != 'digon':
        raise ValueError('This inverse requires a digon reduction')
    ((replacement, _, _), (external1, parallel, external2)), = move.created
    (deleted,) = move.selected
    color = colors.pop(replacement)
    colors[abs(external1)] = colors[abs(external2)] = color
    colors[abs(parallel)], colors[deleted] = (other for other in VALID_COLORS if other != color)


def _cycle(adjacency, start):
    vertex, incoming = start, None
    while True:
        first, second = adjacency[vertex]
        neighbor, edge = second if first[1] == incoming else first
        yield vertex, edge
        vertex, incoming = neighbor, edge
        if vertex == start:
            break


def _marked_arcs(adjacency, vertices):
    """Find alternating arcs between consecutive pairs of marks."""
    remaining = set(vertices)
    arcs = []
    for start in vertices:
        if start in remaining:
            switching = False
            for vertex, edge in _cycle(adjacency, start):
                if vertex in remaining:
                    remaining.remove(vertex)
                    switching = not switching
                if switching:
                    arcs.append(edge)
            if switching:
                return None
    return arcs


def _lift_by_cycles(move, colors):
    # Each replacement edge gives the inherited color to its entire path.
    expanded = colors.copy()
    marked_colors = set()
    for (replacement, _, _), path in move.created:
        color = expanded.pop(replacement)
        marked_colors.add(color)
        for dart in path:
            expanded[abs(dart)] = color

    for restored in VALID_COLORS:
        if restored not in marked_colors:
            adjacency = _adjacency(edge for edge in move.before.edges
                                   if expanded.get(edge[0], restored) != restored)
            arcs = _marked_arcs(adjacency, move.vertices)
            if arcs is not None:
                a, b = (color for color in VALID_COLORS if color != restored)
                for edge in arcs:
                    expanded[edge] = b if expanded[edge] == a else a
                expanded.update(dict.fromkeys(move.selected, restored))
                return expanded
    return None


def _lift_quadrilateral(move, colors):
    (deleted,) = move.selected
    if not any(len(face) == 4 and (deleted in face or -deleted in face) for face in move.before.g_faces):
        return None
    ((p, start, _), _), ((q, _, _), _) = move.created
    a, b = colors[p], colors[q]
    # The direct test failed, so p and q are on different a-b cycles.
    # Switching the cycle of p gives the two edges a common color.
    adjacency = _adjacency(edge for edge in move.after.edges if colors[edge[0]] in (a, b))
    switched = colors.copy()
    for _, edge in _cycle(adjacency, start):
        switched[edge] = b if colors[edge] == a else a
    lifted = _lift_by_cycles(move, switched)
    if lifted is None:
        raise ValueError('S9 quadrilateral inverse failed after the Kempe switch')
    return lifted


def _replacement_paths(move):
    return {edge_id: tuple(map(abs, path)) for (edge_id, _, _), path in move.created}


def _lift_two_triangles(move, colors):
    boundary = move.before.g_faces[move.face]
    first, second = (dart for dart in boundary if abs(dart) in move.selected)
    triangular_darts = {dart for face in move.before.g_faces if len(face) == 3 for dart in face}
    if -first not in triangular_darts or -second not in triangular_darts:
        return None

    # The two single mergers have an odd intermediate face. Only the
    # original double merger is an active-wave move.
    before = replace(move.before, wave=None)
    first_move = _try_move(before, Candidate('single', (first,), move.face), 'restart_wave')
    middle = first_move.after
    middle_face = next(i for i, face in enumerate(middle.g_faces) if second in face)
    second_move = _try_move(middle, Candidate('single', (second,), middle_face), 'restart_wave')

    # Suppression gives the same paths in either reduction. Match the
    # paths by their original edge IDs because their new IDs can differ.
    double_paths = _replacement_paths(move)
    path_colors = {frozenset(double_paths.get(edge, (edge,))): color for edge, color in colors.items()}
    first_paths = _replacement_paths(first_move)
    second_paths = _replacement_paths(second_move)
    sequential = {}
    for edge, _, _ in second_move.after.edges:
        path = frozenset(old for part in second_paths.get(edge, (edge,))
                         for old in first_paths.get(part, (part,)))
        sequential[edge] = path_colors[path]

    for single in (second_move, first_move):
        sequential = _lift_by_cycles(single, sequential)
        if sequential is None:
            raise ValueError('S9 triangle inverse failed during double-merger reconstruction')
    return sequential


def restore_merger_colors(move, colors):
    """Return a lifted coloring when one of the v4 rules applies."""
    lifted = _lift_by_cycles(move, colors)
    if lifted is None:
        if len(move.selected) == 1:
            lifted = _lift_quadrilateral(move, colors)
        else:
            lifted = _lift_two_triangles(move, colors)
    return lifted


def reconstruct_tait(result):
    """Color Theta and apply the v4 inverse rules along one reduction trace."""
    reconstruction = {'status': 'NOT_VERIFIED', 'restored_moves': 0, 'restored_digons': 0,
                      'next_move': None, 'blocked_reason': None, 'edge_colors': []}
    if result.status != 'SUCCESS':
        return reconstruction

    state = result.final
    colors = {edge_id: color for (edge_id, _, _), color in zip(state.edges, VALID_COLORS)}
    pending = None
    restored_moves = restored_digons = 0
    for i in range(len(result.moves) - 1, -1, -1):
        move = result.moves[i]
        if move.kind == 'digon':
            restore_digon_colors(move, colors)
            restored_digons += 1
        else:
            lifted = restore_merger_colors(move, colors)
            if lifted is None:
                pending = i
                break
            colors = lifted
        state = move.undo(state)
        restored_moves += 1

    if not is_well_colored(state.graph(colors)):
        raise ValueError('S9 produced an invalid Tait coloring during reconstruction')
    if pending is None:
        reconstruction['status'] = 'SUCCESS'
    elif restored_moves:
        reconstruction['status'] = 'PARTIAL'
    reconstruction.update(restored_moves=restored_moves, restored_digons=restored_digons, next_move=pending,
                          blocked_reason='no_two_color_lift' if pending is not None else None,
                          edge_colors=[(edge_id, colors[edge_id]) for edge_id, _, _ in state.edges])
    return reconstruction
