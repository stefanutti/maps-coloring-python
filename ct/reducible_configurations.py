"""Small D-reducible configurations of faces and their search in a plane cubic map.

A configuration is a disc of faces with prescribed lengths. It is D-reducible
when every Tait coloring outside the disc extends to its inside after some
Kempe switches outside the disc. Deleting any inner edge that lies on two
different faces of such a disc is therefore a step with a proven inverse.
See docs/proof/certified_even_waves-v1.md.

S11 uses the catalogue with a ring of at most 11 edges. S12 adds the large one,
which makes the set unavoidable for the maps without short splitting cuts.
See docs/proof/short_separating_cycles-v1.md.
"""

from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import permutations
from pathlib import Path

from even_face_wave_reducible import _noncrossing_matchings


CATALOGUE_FILE = Path(__file__).with_suffix('.txt')
LARGE_CATALOGUE_FILE = CATALOGUE_FILE.with_name('reducible_configurations_large.txt')


def parse_configuration(configuration):
    """Return the neighbor lists of a configuration, with None for outside faces."""
    return [[None if letter == '-' else ord(letter) - ord('a') for letter in word] for word in configuration.split()]


def walk_boundary(faces):
    """Walk once around a configuration.

    Return the outgoing edges in cyclic order, each as a face and the side that
    precedes the edge, and the outside faces met by each face of the
    configuration. Outside face k lies between the outgoing edges k-1 and k.
    """
    i, j = start = next((i, j) for i, face in enumerate(faces) for j in range(len(face))
                        if face[j] is None and face[j - 1] is None)
    outgoing = []
    outside = [set() for _ in faces]
    while not outgoing or (i, j) != start:
        outside[i].add(len(outgoing))
        following = (j + 1) % len(faces[i])
        neighbor = faces[i][following]
        if neighbor is None:
            outgoing.append((i, j))
            j = following
        else:
            i, j = neighbor, (faces[neighbor].index(i) + 1) % len(faces[neighbor])
    return outgoing, outside


def _load_catalogue(path):
    """Group the configurations of a catalogue file by ring size, the number of outgoing edges."""
    catalogue = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line.startswith('#'):
            outgoing, _ = walk_boundary(parse_configuration(line))
            catalogue.setdefault(len(outgoing), []).append(line)
    return catalogue


CATALOGUE = _load_catalogue(CATALOGUE_FILE)


@lru_cache(maxsize=None)
def large_catalogue():
    """Read the configurations that S12 adds, only when a map needs them."""
    return _load_catalogue(LARGE_CATALOGUE_FILE)


@lru_cache(maxsize=None)
def _partial_switches(positions):
    """List, for every planar pairing of the positions, the switches of some of its chains.

    A switch is a mask with 1 in the two-bit digits of the switched positions.
    One chain stays fixed: switching the other ones instead of it only renames
    the two colors.
    """
    pairings = []
    for chains in _noncrossing_matchings(list(positions)):
        masks = [0]
        for i, j in chains[1:]:
            masks += [mask | 1 << 2 * i | 1 << 2 * j for mask in masks]
        pairings.append(masks[1:])
    return pairings


def _boundary_words(ring):
    """List the colorings of the outgoing edges up to a permutation of the colors."""
    words = [((1,), 1)]
    for _ in range(ring - 1):
        words = [(word + (color,), max(used, color)) for word, used in words for color in range(1, min(used + 1, 3) + 1)]
    return [word for word, _ in words if len({word.count(color) % 2 for color in (1, 2, 3)}) == 1]


def _extends_inside(faces, outside, word):
    """Try to give four colors to the faces inside, once those outside are fixed."""
    colors = [0]
    for color in word[:-1]:
        colors.append(colors[-1] ^ color)
    chosen = []

    def extend():
        i = len(chosen)
        if i == len(faces):
            return True
        used = {colors[k] for k in outside[i]} | {chosen[j] for j in faces[i] if j is not None and j < i}
        for color in {0, 1, 2, 3} - used:
            chosen.append(color)
            if extend():
                return True
            chosen.pop()
        return False
    return extend()


@lru_cache(maxsize=None)
def _outline(configuration):
    faces = parse_configuration(configuration)
    return faces, walk_boundary(faces)[1]


def extends_inside(configuration, word):
    """Tell whether the colors 1, 2, 3 of the outgoing edges extend to the whole configuration."""
    return _extends_inside(*_outline(configuration), word)


@lru_cache(maxsize=None)
def reducibility_levels(configuration):
    """Certify that a configuration is D-reducible.

    Colors are 1, 2 and 3, and a word packs the colors of the outgoing edges in
    two-bit digits. Level zero contains the words that extend inside. A word
    has level k when, for some color, every planar arrangement of the chains in
    the other two colors has a switch to a lower level. Switching the two
    colors other than c is an exclusive or with c.
    Raise ValueError when some word has no level.
    """
    faces = parse_configuration(configuration)
    outgoing, outside = walk_boundary(faces)
    levels = {}

    def assign(word, level):
        for names in permutations((1, 2, 3)):
            levels[sum(names[color - 1] << 2 * i for i, color in enumerate(word))] = level

    waiting = []
    for word in _boundary_words(len(outgoing)):
        if _extends_inside(faces, outside, word):
            assign(word, 0)
        else:
            packed = sum(color << 2 * i for i, color in enumerate(word))
            waiting.append((word, packed, [
                (fixed, _partial_switches(tuple(i for i, color in enumerate(word) if color != fixed))) for fixed in (1, 2, 3)]))
    level = 0
    while waiting:
        level += 1
        reached, blocked = [], []
        for item in waiting:
            _, packed, choices = item
            lower = any(all(any(packed ^ fixed * mask in levels for mask in masks) for masks in pairings)
                        for fixed, pairings in choices)
            (reached if lower else blocked).append(item)
        if not reached:
            raise ValueError(f'The configuration {configuration} is not D-reducible')
        for word, _, _ in reached:
            assign(word, level)
        waiting = blocked
    return levels


@dataclass(frozen=True)
class Pattern:
    """A configuration, or its mirror image, read from one side of one of its pentagons.

    Deleting that side, and then the hexagon's side if there is one, leaves an
    even face. Faces are numbered in the order in which the reading meets them,
    starting with the pentagon and the neighbor across the side. Offsets follow
    the orientation of the map. The turn is 1 for the configuration as written
    and -1 for its mirror image.
    """
    configuration: str
    turn: int
    lengths: tuple
    inside: tuple
    outside: tuple
    outgoing: tuple
    hexagon: int
    # The greatest distance of a face from the pentagon, through faces of the configuration.
    radius: int

    def place(self, faces, face_of, index, position):
        """Match the pattern at one side of a pentagon, or return None.

        The result lists the matched faces, each with the position of the side
        from which the reading enters it.
        """
        placed = [(index, position)]
        used = {index}
        for i, offset, target, back in self.inside:
            dart = self._side(faces, placed[i], offset)
            other = face_of[-dart]
            is_new = target == len(placed)
            if is_new and (len(faces[other]) != self.lengths[target] or other in used):
                return None
            entry = other, (faces[other].index(-dart) - back) % len(faces[other])
            if is_new:
                placed.append(entry)
                used.add(other)
            elif placed[target] != entry:
                return None
        if any(face_of[-self._side(faces, placed[i], offset)] in used for i, offset in self.outside):
            return None
        return placed

    def _side(self, faces, entry, offset):
        index, position = entry
        return faces[index][(position + offset) % len(faces[index])]

    def outgoing_vertices(self, faces, placed, darts):
        """Return the ends of the outgoing edges on the matched configuration, in cyclic order."""
        return [darts[self._side(faces, placed[i], offset)][self.turn == 1] for i, offset in self.outgoing]


def _read(configuration, faces, outgoing, start, side, turn):
    """Read a configuration, or its mirror image when turn is -1, from one side of a pentagon.

    Return None without an even step there.
    """
    order, number, distance = [(start, side)], {start: 0}, [0]
    inside, outside = [], []
    for i, base in order:
        length = len(faces[i])
        for offset in range(length):
            neighbor = faces[i][(base + turn * offset) % length]
            if neighbor is None:
                outside.append((number[i], offset))
            else:
                back = faces[neighbor].index(i)
                if neighbor not in number:
                    number[neighbor] = len(order)
                    order.append((neighbor, back))
                    distance.append(distance[number[i]] + 1)
                target = number[neighbor]
                entry = order[target][1]
                inside.append((number[i], offset, target, turn * (back - entry) % len(faces[neighbor])))
    hexagon = 0
    if len(faces[order[1][0]]) % 2 == 0:
        ends = (faces[start][(side + turn) % 5], faces[start][(side - turn) % 5])
        hexagon = next((number[face] for face in ends if face is not None and len(faces[face]) == 6), None)
    if hexagon is None:
        return None
    base = dict(order)
    return Pattern(configuration, turn, tuple(len(faces[i]) for i, _ in order), tuple(inside), tuple(outside),
                   tuple((number[i], turn * (j - base[i]) % len(faces[i])) for i, j in outgoing), hexagon, distance[-1])


def _index(configurations):
    """Group the readings of some configurations by the length across the deleted side."""
    by_length = defaultdict(dict)
    for configuration in configurations:
        faces = parse_configuration(configuration)
        outgoing, _ = walk_boundary(faces)
        for i, face in enumerate(faces):
            if len(face) == 5:
                for side in (side for side in range(5) if face[side] is not None):
                    for turn in (1, -1):
                        pattern = _read(configuration, faces, outgoing, i, side, turn)
                        if pattern is not None:
                            # A symmetric configuration has several equal readings.
                            key = pattern.lengths, pattern.inside
                            by_length[pattern.lengths[1]].setdefault(key, pattern)
    return {length: tuple(found.values()) for length, found in by_length.items()}


@lru_cache(maxsize=None)
def patterns():
    """Group the readings of the catalogue by ring size and by the length across the deleted side."""
    return {ring: _index(configurations) for ring, configurations in CATALOGUE.items()}


@lru_cache(maxsize=None)
def large_patterns(ring):
    """Do the same for one ring size of the large catalogue."""
    return _index(large_catalogue()[ring])
