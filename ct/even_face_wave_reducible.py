"""Reducible-first even-face waves with their Tait inverse, the S10 strategy.

Every deleted edge lies on a face of length at most five. Mergers on digons,
triangles, quadrilaterals and Birkhoff diamonds are inverted for every Tait
coloring of the smaller graph. The remaining pentagon mergers use a Kempe
rotation. When it closes on itself, one switch of an inner Kempe cycle is tried
from each of its colorings. S10 stops only when none of these switches helps.
See docs/proof/reducible_first_even_waves-v1.md.
"""

from collections import Counter, defaultdict
from dataclasses import replace
from functools import lru_cache
from itertools import combinations, product
import logging

from ct_graph_utils import VALID_COLORS, is_well_colored
from even_face_wave import Candidate, Result, WaveState, _FaceAdjacency, _darts, _try_move


logger = logging.getLogger(__name__)
MODE = 'reducible_first'
CLOSED_ROTATION = 'closed_kempe_rotation'


def _around(faces, adjacency, index):
    """List each side of a face with its neighbor and the faces at its two ends."""
    face = faces[index]
    neighbors = [adjacency.face_of[-dart] for dart in face]
    return [(dart, neighbors[i], neighbors[i - 1], neighbors[(i + 1) % len(face)]) for i, dart in enumerate(face)]


def _share_one_edge(adjacency, first, second):
    return adjacency.shared.get((min(first, second), max(first, second)), 0) == 1


def _is_diamond(faces, adjacency, hub, other_hub, tip, other_tip):
    """Recognize four pentagons around one edge whose union is a disc."""
    return (all(len(faces[i]) == 5 for i in (hub, other_hub, tip, other_tip))
            and tip != other_tip and (min(tip, other_tip), max(tip, other_tip)) not in adjacency.shared
            and all(_share_one_edge(adjacency, i, j)
                    for i, j in ((hub, other_hub), (hub, tip), (hub, other_tip), (other_hub, tip), (other_hub, other_tip))))


def _select_quadrilateral_side(faces, adjacency, index, rank):
    """Shorten the opposite pair of neighbors that contains the shortest face."""
    options = [(min(len(faces[a]), len(faces[b])), len(faces[a]) + len(faces[b]), -len(faces[neighbor]), rank(dart), dart)
               for dart, neighbor, a, b in _around(faces, adjacency, index) if _share_one_edge(adjacency, index, neighbor)]
    return min(options)[-1]


def _select_pentagon_step(faces, adjacency, rank):
    """Choose one merger, or two at a common vertex, that ends with an even face.

    Return whether the edge is the center of a diamond, the pentagon, the side
    to delete and the hexagon of a second merger, if any.
    The lemma in the S10 document proves that a candidate exists whenever
    every face has length at least five.
    """
    best = None
    for index, face in enumerate(faces):
        if len(face) == 5:
            for dart, neighbor, a, b in _around(faces, adjacency, index):
                hexagon = None
                if len(faces[neighbor]) % 2 == 0:
                    hexagon = next((side for side in (a, b) if len(faces[side]) == 6
                                    and _share_one_edge(adjacency, side, index)
                                    and _share_one_edge(adjacency, side, neighbor)), None)
                if (len(faces[neighbor]) % 2 or hexagon is not None) and _share_one_edge(adjacency, index, neighbor):
                    key = (not _is_diamond(faces, adjacency, index, neighbor, a, b),
                           len(faces[a]) + len(faces[b]), -len(faces[neighbor]), rank(dart))
                    if best is None or key < best[0]:
                        best = key, index, dart, hexagon
    if best is None:
        raise RuntimeError('S10 found no even pentagon step')
    return not best[0][0], *best[1:]


def _select_side(faces, adjacency, index, rank):
    """Choose the side to delete on a face below five."""
    if len(faces[index]) == 4:
        return _select_quadrilateral_side(faces, adjacency, index, rank)
    return min(faces[index], key=rank)


def _select_small_face(faces, adjacency, rank):
    """Return a side of the shortest face below five, with faces ranked by their vertices."""
    length = min(map(len, faces))
    if length >= 5:
        return None
    index = min((i for i, face in enumerate(faces) if len(face) == length), key=lambda i: min(map(rank, faces[i])))
    return index, _select_side(faces, adjacency, index, rank)


def _keeps_wave_even(state, adjacency, index, dart):
    """Predict the wave parity after a merger on a face below five."""
    if state.wave is None or len(state.g_faces[index]) == 2:
        return True
    _, neighbor, a, b = next(side for side in _around(state.g_faces, adjacency, index) if side[0] == dart)
    absorbed = neighbor == state.wave and len(state.g_faces[index]) % 2
    return ((a, b).count(state.wave) + absorbed) % 2 == 0


def reduce_to_theta_reducible_first(g_faces, stats=None):
    """Reduce to Theta deleting only edges on faces of length at most five.

    The optional dictionary receives the SELECT-S10-* and S10-MAX-FACE counters.
    """
    stats = {} if stats is None else stats
    initial = state = WaveState.from_faces(g_faces)
    order = {}
    for face in g_faces:
        for u, _ in face:
            order.setdefault(u, len(order))
    moves = []

    def close_wave():
        # The active face lost its parity or gives way to a new wave.
        nonlocal state
        if state.wave is not None:
            state = replace(state, wave=None)
            moves[-1] = replace(moves[-1], after=state)

    def apply(stat, kind, dart, index, adjacency):
        nonlocal state
        first, second = (len(state.g_faces[i]) for i in (index, adjacency.face_of[-dart]))
        merged = first + second - 4
        moves.append(_try_move(state, Candidate(kind, (dart,), index), MODE, adjacency=adjacency))
        state = moves[-1].after
        stats[stat] = stats.get(stat, 0) + 1
        stats['S10-MAX-FACE'] = max(stats.get('S10-MAX-FACE', 0), merged)
        logger.info('S10 step %s: %s edge %s (case: %s, %s -> %s, faces left: %s)',
                    len(moves), stat, darts[dart], first, second, merged, len(state.g_faces))

    while not state.is_theta:
        darts = _darts(state.edges)
        adjacency = _FaceAdjacency(state.g_faces)

        def rank(dart):
            # Vertices keep their names through every merger.
            u, v = darts[dart]
            return order[u], order[v]

        small = _select_small_face(state.g_faces, adjacency, rank)
        if small is not None:
            index, dart = small
            if not _keeps_wave_even(state, adjacency, index, dart):
                close_wave()
            length = len(state.g_faces[index])
            apply(f'SELECT-S10-F{length}', 'digon' if length == 2 else 'single', dart, index, adjacency)
        else:
            diamond, index, dart, hexagon = _select_pentagon_step(state.g_faces, adjacency, rank)
            close_wave()
            if hexagon is None:
                apply('SELECT-S10-DIAMOND' if diamond else 'SELECT-S10-F5-ODD', 'start', dart, index, adjacency)
            else:
                # The hexagon loses the common vertex. It is then a pentagon
                # and meets the merged face along a single replacement edge.
                (between,) = {abs(d) for d in state.g_faces[index]} & {abs(d) for d in state.g_faces[hexagon]}
                apply('SELECT-S10-F5-EVEN', 'single', dart, index, adjacency)
                edge = next(edge_id for (edge_id, _, _), path in moves[-1].created if between in map(abs, path))
                darts, adjacency = _darts(state.edges), _FaceAdjacency(state.g_faces)
                dart = min((edge, -edge), key=lambda d: len(state.g_faces[adjacency.face_of[d]]))
                apply('SELECT-S10-F5-HEXAGON', 'start', dart, adjacency.face_of[dart], adjacency)
    return Result('SUCCESS', 'theta', MODE, initial, state, tuple(moves), ())


class TaitState:
    """A Tait coloring that follows the inverse mergers in place."""

    def __init__(self, edges, colors):
        self.ends = {}
        self.at = defaultdict(set)
        self.colors = dict(colors)
        self.rules = Counter()
        for edge in edges:
            self._add(edge)

    def _add(self, record):
        edge, u, v = record
        self.ends[edge] = u, v
        self.at[u].add(edge)
        self.at[v].add(edge)

    def _discard(self, record):
        edge, u, v = record
        del self.ends[edge]
        self.at[u].discard(edge)
        self.at[v].discard(edge)

    def expand(self, removed_edges, created):
        """Restore the edges of one merger, leaving the deleted edge uncolored."""
        for record, path in created:
            self._discard(record)
            color = self.colors.pop(record[0])
            self.colors.update((abs(dart), color) for dart in path)
        for record in removed_edges:
            self._add(record)

    def contract(self, removed_edges, created):
        """Undo expand() on an unchanged coloring."""
        for record in removed_edges:
            self._discard(record)
        for record, path in created:
            self._add(record)
            self.colors[record[0]] = self.colors[abs(path[0])]
        for edge, _, _ in removed_edges:
            self.colors.pop(edge, None)

    def _walk(self, start, edge, pair, stops):
        """Follow two alternating colors from a vertex to the next stop."""
        path = []
        vertex = start
        while not path or vertex not in stops:
            if path:
                edge = next(other for other in self.at[vertex] if other != edge and self.colors[other] in pair)
            path.append(edge)
            u, v = self.ends[edge]
            vertex = v if vertex == u else u
        return vertex, path

    def _flip(self, path, pair):
        first, second = pair
        for edge in path:
            self.colors[edge] = second if self.colors[edge] == first else first

    def _colored_side(self, vertex, deleted):
        return min(edge for edge in self.at[vertex] if edge != deleted)

    def insert_directly(self, deleted):
        """Reinsert an edge whose ends lie on one bicolored cycle."""
        u, v = self.ends[deleted]
        first, second = self._colored_side(u, deleted), self._colored_side(v, deleted)
        for restored in VALID_COLORS:
            if restored not in (self.colors[first], self.colors[second]):
                pair = tuple(color for color in VALID_COLORS if color != restored)
                end, path = self._walk(u, first, pair, (u, v))
                if end == v:
                    self._flip(path, pair)
                    self.colors[deleted] = restored
                    return True
        return False

    def insert_on_quadrilateral(self, deleted):
        """Switch the whole cycle through one end, then reinsert the edge."""
        u, v = self.ends[deleted]
        first, second = self._colored_side(u, deleted), self._colored_side(v, deleted)
        pair = self.colors[first], self.colors[second]
        _, path = self._walk(u, first, pair, (u, v))
        self._flip(path, pair)
        if not self.insert_directly(deleted):
            raise ValueError('S10 quadrilateral inverse failed after the Kempe switch')

    def fill(self, region):
        """Color the uncolored edges of a bounded region by exact search."""
        options = {}
        for edge in region:
            if edge not in self.colors:
                used = {self.colors.get(other) for vertex in self.ends[edge] for other in self.at[vertex]}
                options[edge] = [color for color in VALID_COLORS if color not in used]
        if not options:
            return True
        edge = min(options, key=lambda item: (len(options[item]), item))
        for color in options[edge]:
            self.colors[edge] = color
            if self.fill(region):
                return True
            del self.colors[edge]
        return False

    def _terminals(self, vertices, region):
        return [next(edge for edge in self.at[vertex] if edge not in region) for vertex in vertices]

    def insert_in_diamond(self, region, vertices):
        """Recolor a Birkhoff diamond after at most five rounds of Kempe switches."""
        for edge in region:
            self.colors.pop(edge, None)
        levels = diamond_levels()
        terminals = self._terminals(vertices, region)
        word = tuple(self.colors[edge] for edge in terminals)
        rounds = 0
        while levels[word]:
            best = None
            for fixed in VALID_COLORS:
                pair = tuple(color for color in VALID_COLORS if color != fixed)
                chains = []
                pending = {i for i in range(6) if word[i] != fixed}
                while pending:
                    i = min(pending)
                    end, path = self._walk(vertices[i], terminals[i], pair, vertices)
                    j = vertices.index(end)
                    pending -= {i, j}
                    chains.append(((i, j), path))
                for switched, target in _switched_words(word, pair, [ends for ends, _ in chains]):
                    if best is None or levels[target] < levels[best[0]]:
                        best = target, pair, [chains[k][1] for k in switched]
            if levels[best[0]] >= levels[word]:
                raise ValueError('S10 diamond switches failed to reach a lower level')
            word, pair, paths = best
            for path in paths:
                self._flip(path, pair)
            rounds += 1
        if not self.fill(region):
            raise ValueError('S10 diamond could not be recolored')
        self.rules['longest_diamond'] = max(self.rules['longest_diamond'], rounds)

    def insert_on_pentagon(self, region, vertices):
        """Rotate the single colors, with one inner switch when the rotation closes.

        Every coloring on a closed orbit is blocked. Each inner cycle of each
        of them is tried in turn, and a failed trial returns to the orbit.
        Return the applied rule, or None with the coloring unchanged.
        """
        saved = {edge: self.colors.pop(edge) for edge in region if edge in self.colors}
        left, orbit = self._rotate(region, vertices)
        if left:
            return 'rotation'
        terminals = self._terminals(vertices, region)
        fixed = self._singles(terminals)[1]
        for _ in range(orbit):
            for path, pair in self._inner_cycles(vertices):
                self._flip(path, pair)
                if self._rotate(region, vertices)[0]:
                    return 'inner_switch'
                self._flip(path, pair)
            fixed, *_ = self._move_single(vertices, terminals, fixed)
        self.colors.update(saved)
        return None

    def _inner_cycles(self, vertices):
        """List the bicolored cycles that do not reach the open pentagon."""
        cycles = []
        for pair in combinations(VALID_COLORS, 2):
            edges = {edge for edge, color in self.colors.items() if color in pair}
            for vertex in vertices:
                (terminal,) = (edge for edge in self.at[vertex] if edge in self.colors)
                if terminal in edges:
                    edges.difference_update(self._walk(vertex, terminal, pair, vertices)[1])
            while edges:
                edge = min(edges)
                start = self.ends[edge][0]
                cycles.append((self._walk(start, edge, pair, (start,))[1], pair))
                edges.difference_update(cycles[-1][0])
        return cycles

    def _singles(self, terminals):
        """Return the two positions whose color appears once around a pentagon."""
        word = [self.colors[edge] for edge in terminals]
        return [i for i in range(5) if word.count(word[i]) == 1]

    def _move_single(self, vertices, terminals, fixed):
        """Switch the chain of one single color, preferring a switch that unblocks the pentagon.

        Return its new position, which stays fixed in the next step, with the
        switched chain and its colors.
        """
        singles = self._singles(terminals)
        (common,) = {self.colors[edge] for i, edge in enumerate(terminals) if i not in singles}
        chains = {}
        for i in singles:
            pair = common, self.colors[terminals[i]]
            end, path = self._walk(vertices[i], terminals[i], pair, vertices)
            chains[i] = vertices.index(end), path, pair
        exits = [i for i in singles if (chains[i][0] - sum(singles) + i) % 5 in (1, 4)]
        end, path, pair = chains[exits[0] if exits else sum(singles) - fixed]
        self._flip(path, pair)
        return end, path, pair

    def _rotate(self, region, vertices):
        """Move the two single colors around a pentagon until it can be colored.

        The rotation is a permutation of the finitely many blocked colorings,
        so it either leaves them or returns to its exact starting coloring.
        Return whether it left them and the number of steps.
        """
        terminals = self._terminals(vertices, region)
        original = {}
        start = fixed = None
        steps = 0
        while not self.fill(region):
            if steps == 0:
                start = fixed = self._singles(terminals)[1]
            elif not original and fixed == start:
                return False, steps
            fixed, path, (first, second) = self._move_single(vertices, terminals, fixed)
            for edge in path:
                current = self.colors[edge]
                if original.setdefault(edge, first if current == second else second) == current:
                    del original[edge]
            steps += 1
        self.rules['longest_rotation'] = max(self.rules['longest_rotation'], steps)
        return True, steps


def _switched_words(word, pair, chains):
    """Enumerate the boundary words reached by switching some Kempe chains."""
    first, second = pair
    for size in range(1, len(chains) + 1):
        for switched in combinations(range(len(chains)), size):
            ends = {i for k in switched for i in chains[k]}
            yield switched, tuple((second if color == first else first) if i in ends else color
                                  for i, color in enumerate(word))


def _noncrossing_matchings(points):
    if not points:
        yield []
    for k in range(1, len(points), 2):
        for inside in _noncrossing_matchings(points[1:k]):
            for outside in _noncrossing_matchings(points[k + 1:]):
                yield [(points[0], points[k])] + inside + outside


@lru_cache(maxsize=None)
def diamond_levels():
    """Certify that the Birkhoff diamond is D-reducible.

    Level zero contains the boundary words that extend inside the diamond. A
    word has level k when some pair of colors reaches a lower level for every
    planar arrangement of its Kempe chains outside the diamond.
    """
    inner = 'u-v v-v1 v1-p p-u1 u1-u u-u2 u2-n n-v2 v2-v u1-a1 a1-a2 a2-u2 v2-b1 b1-b2 b2-v1'.split()
    boundary = ('p', 'a1', 'a2', 'n', 'b1', 'b2')
    edges = [(i, *record.split('-')) for i, record in enumerate(inner)]
    edges += [(15 + i, name, f'outside {name}') for i, name in enumerate(boundary)]
    words = [word for word in product(VALID_COLORS, repeat=6)
             if len({word.count(color) % 2 for color in VALID_COLORS}) == 1]
    levels = {word: 0 for word in words if TaitState(edges, {15 + i: color for i, color in enumerate(word)}).fill(range(15))}
    level = 0
    while len(levels) < len(words):
        level += 1
        reached = [word for word in words if word not in levels and any(
            all(any(target in levels for _, target in _switched_words(word, pair, chains))
                for chains in _noncrossing_matchings([i for i in range(6) if word[i] in pair]))
            for pair in combinations(VALID_COLORS, 2))]
        if not reached:
            raise ValueError('The Birkhoff diamond is not D-reducible')
        levels.update(dict.fromkeys(reached, level))
    return levels


def _rotated(face, dart):
    position = face.index(dart)
    return face[position:] + face[:position]


def _diamond_region(faces, darts, index, dart):
    """Return the inner edges and the ordered boundary vertices of a diamond."""
    adjacency = _FaceAdjacency(faces)
    _, neighbor, a, b = next(side for side in _around(faces, adjacency, index) if side[0] == dart)
    if not _is_diamond(faces, adjacency, index, neighbor, a, b):
        return None
    # With the hub edge u-v first, the four faces read u v v1 p u1,
    # v u u2 n v2, u u1 a1 a2 u2 and v v2 b1 b2 v1.
    hub = _rotated(faces[index], dart)
    other_hub = _rotated(faces[neighbor], -dart)
    at_u = _rotated(faces[a], -hub[4])
    at_v = _rotated(faces[b], -other_hub[4])
    region = {abs(d) for boundary in (hub, other_hub, at_u, at_v) for d in boundary}
    return region, [darts[d][0] for d in (hub[3], at_u[2], at_u[3], other_hub[3], at_v[2], at_v[3])]


def reinsert(state, deleted, length, pentagon, diamond):
    """Color an expanded edge that lay on a face of the given length.

    The last two arguments return the inner edges and the ordered boundary
    vertices of the pentagon and of the diamond, or None without a diamond.
    """
    kind = {2: 'digon', 3: 'triangle', 4: 'quadrilateral', 5: 'pentagon'}.get(length, 'large')
    if state.insert_directly(deleted):
        rule = 'direct'
    elif length == 4:
        state.insert_on_quadrilateral(deleted)
        rule = 'one_switch'
    elif length < 4:
        raise ValueError(f'S10 {kind} inverse failed')
    elif length > 5:
        return False
    else:
        region = diamond()
        if region is not None:
            state.insert_in_diamond(*region)
            rule = 'diamond'
        else:
            rule = state.insert_on_pentagon(*pentagon())
            if rule is None:
                return False
    state.rules[f'{kind}_{rule}'] += 1
    return True


def restore_colors(move, state):
    """Invert one single merger, or leave the coloring unchanged when it is blocked."""
    (deleted,) = move.selected
    faces = move.before.g_faces
    face = faces[move.face]
    darts = _darts(move.before.edges)
    state.expand(move.removed_edges, move.created)
    dart = deleted if deleted in face else -deleted
    restored = reinsert(state, deleted, len(face),
                        lambda: ({abs(d) for d in face}, [darts[d][0] for d in _rotated(face, dart)]),
                        lambda: _diamond_region(faces, darts, move.face, dart))
    if not restored:
        state.contract(move.removed_edges, move.created)
    return restored


def reconstruct_tait_reducible_first(result):
    """Color Theta and invert an S10 trace with the proven and rotation rules."""
    final = result.final
    state = TaitState(final.edges, {edge: color for (edge, _, _), color in zip(final.edges, VALID_COLORS)})
    pending = None
    restored_digons = 0
    for i in range(len(result.moves) - 1, -1, -1):
        if not restore_colors(result.moves[i], state):
            pending = i
            break
        restored_digons += result.moves[i].kind == 'digon'
    reached = result.initial if pending is None else result.moves[pending].after
    if not is_well_colored(reached.graph(state.colors)):
        raise ValueError('S10 produced an invalid Tait coloring during reconstruction')
    restored_moves = len(result.moves) if pending is None else len(result.moves) - 1 - pending
    status = 'SUCCESS' if pending is None else 'PARTIAL' if restored_moves else 'NOT_VERIFIED'
    return {'status': status, 'restored_moves': restored_moves, 'restored_digons': restored_digons,
            'next_move': pending, 'blocked_reason': CLOSED_ROTATION if pending is not None else None,
            'rules': dict(sorted(state.rules.items())), 'edge_colors': [(edge, state.colors[edge]) for edge, _, _ in reached.edges]}

