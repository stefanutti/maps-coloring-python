"""Reducible-first selection and its Tait inverse, the S10 strategy."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
import logging
from pathlib import Path
import subprocess
import sys

import networkx as nx
import pytest


CT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CT), str(CT / 'experiments')]

from ct_graph_utils import VALID_COLORS, faces_by_vertices, is_well_colored
from even_face_wave import WaveState, validate
from even_face_wave_reducible import (TaitState, diamond_levels, reconstruct_tait_reducible_first,
                                      reduce_to_theta_reducible_first, restore_colors)
from even_face_wave_tait import reconstruct_tait
from even_face_wave import reduce_to_theta
from reducible_first_study import color_map, faces_from_rotation, load_map, plantri_map, reduce_map
from short_cuts import find_splitting_cut


# The Kempe rotation closed on these maps before diamonds got their own rule.
CLOSED_22 = ('22 bcdef,afghic,abijd,acjke,adklf,aelmgb,bfmnoh,bgopqi,bhqrjc,cirkd,djrle,ekrsmf,flstng,gmtuo,gnuph,houvq,'
             'hpvsri,iqslkj,lrqvtm,msvun,ntvpo,putsq')
CLOSED_26 = ('26 bcdefg,aghijkc,abkld,aclme,admnf,aenopqrg,afrhb,bgrsi,bhstj,bituk,bjuvwlc,ckwmd,dlwne,emwvxof,fnxyp,foyzq,'
             'fpztsr,fqshg,hrqti,isqzuj,jtzyxvk,kuxnw,kvnml,nvuyo,oxuzp,pyutq')
# Colors of the faces of s10-blocked-pentagon-87.planar, in the order of the file. The dash is the open pentagon.
# Both are by Michael Amor Righi, see examples/planar/s10-blocked-pentagon-87.LICENSE.txt.
BLOCKED_87 = '-abacddbabcbcdcdadbbadccabdabcdcdacbdabaccdabdccbadabcbdcdbacbcabddacbcdaadcbcadcbcbaaa'


def embedding(graph):
    return [list(zip(face, face[1:] + face[:1])) for face in faces_by_vertices(graph)]


def joined_dodecahedra():
    """Two dodecahedra joined through a two-edge cut, with no face below five."""
    first = nx.dodecahedral_graph()
    graph = nx.disjoint_union(first, first)
    graph.remove_edges_from([(0, 1), (20, 21)])
    graph.add_edges_from([(0, 20), (1, 21)])
    return graph


MAPS = {
    'tetrahedron': lambda: embedding(nx.tetrahedral_graph()),
    'cube': lambda: embedding(nx.cubical_graph()),
    'dodecahedron': lambda: embedding(nx.dodecahedral_graph()),
    'two-edge cut': lambda: embedding(joined_dodecahedra()),
    'random 60': lambda: load_map('r1:60:2'),
    'random 150': lambda: load_map('r1:150:3'),
    'digons': lambda: load_map('r2:60:1'),
    'waterworld-8': lambda: load_map(str(CT / 'examples/planar/waterworld-8.planar')),
    'inner switch 27': lambda: load_map(str(CT / 'examples/planar/s10-inner-switch-27.planar')),
    'blocked pentagon 87': lambda: load_map(str(CT / 'examples/planar/s10-blocked-pentagon-87.planar')),
    'closed rotation 22': lambda: plantri_map(CLOSED_22),
    'closed rotation 26': lambda: plantri_map(CLOSED_26),
}


@pytest.mark.parametrize('name', MAPS)
def test_s10_reaches_theta_on_short_faces_and_restores_the_map(name):
    result = reduce_to_theta_reducible_first(MAPS[name]())

    assert result.final.is_theta
    for i, move in enumerate(result.moves):
        validate(move.after)
        assert len(move.before.g_faces[move.face]) <= 5
        assert move.before == (result.moves[i - 1].after if i else result.initial)
        # Only the first merger of a two-merger step may leave an odd face.
        if move.kind == 'start':
            merged = [len(face) for face in move.before.g_faces if {abs(dart) for dart in face} & set(move.selected)]
            assert len(merged) == 2 and sum(merged) % 2 == 0
    reconstruction = reconstruct_tait_reducible_first(result)
    assert reconstruction['status'] == 'SUCCESS' and reconstruction['restored_moves'] == len(result.moves)
    assert is_well_colored(result.initial.graph(dict(reconstruction['edge_colors'])))


def test_s10_logs_every_reduction_step_and_counts_it(caplog):
    stats = {}
    with caplog.at_level(logging.INFO, logger='even_face_wave_reducible'):
        result = reduce_to_theta_reducible_first(MAPS['inner switch 27'](), stats)

    steps = [message for message in caplog.messages if message.startswith('S10 step ')]
    assert len(steps) == len(result.moves)
    assert steps[0] == 'S10 step 1: SELECT-S10-F5-ODD edge (35, 36) (case: 5, 7 -> 8, faces left: 26)'
    assert sum(count for name, count in stats.items() if name.startswith('SELECT-S10-')) == len(result.moves)
    assert stats['SELECT-S10-DIAMOND'] == 1 and stats['S10-MAX-FACE'] == 8


def test_s10_completes_where_s9_stops():
    faces = MAPS['waterworld-8']()

    assert reconstruct_tait(reduce_to_theta(faces))['status'] == 'PARTIAL'
    assert reconstruct_tait_reducible_first(reduce_to_theta_reducible_first(faces))['status'] == 'SUCCESS'


def test_inner_switch_is_needed_on_one_known_map():
    result = reduce_to_theta_reducible_first(MAPS['inner switch 27']())

    assert reconstruct_tait_reducible_first(result)['rules']['pentagon_inner_switch'] == 1


def test_birkhoff_diamond_is_d_reducible():
    levels = diamond_levels()

    assert len(levels) == 183
    assert Counter(levels.values()) == {0: 96, 1: 27, 2: 12, 3: 24, 4: 18, 5: 6}


def colorings(edges):
    """Enumerate all Tait colorings, fixing the colors at one vertex."""
    state = TaitState(edges, {})
    first = next(iter(state.at))
    state.colors.update(zip(sorted(state.at[first]), VALID_COLORS))

    def extend():
        options = {edge: [color for color in VALID_COLORS
                          if all(state.colors.get(other) != color for v in ends for other in state.at[v])]
                   for edge, ends in state.ends.items() if edge not in state.colors}
        if not options:
            yield dict(state.colors)
        else:
            edge = min(options, key=lambda item: len(options[item]))
            for color in options[edge]:
                state.colors[edge] = color
                yield from extend()
                del state.colors[edge]
    yield from extend()


def test_proven_rules_invert_every_coloring_of_the_smaller_graph():
    checked = Counter()
    for name in ('dodecahedron', 'two-edge cut', 'waterworld-8', 'closed rotation 22'):
        for move in reduce_to_theta_reducible_first(MAPS[name]()).moves:
            if move.after.vertex_count <= 28:
                for colors in colorings(move.after.edges):
                    state = TaitState(move.after.edges, colors)
                    if restore_colors(move, state):
                        assert is_well_colored(move.before.graph(state.colors))
                        checked.update(rule for rule in state.rules if not rule.startswith('longest'))
                    else:
                        # Only an open pentagon may block, with its coloring intact.
                        assert len(move.before.g_faces[move.face]) == 5
                        assert state.colors == colors
                        checked['blocked'] += 1
    assert min(checked[rule] for rule in ('triangle_direct', 'quadrilateral_direct', 'quadrilateral_one_switch',
                                          'pentagon_direct', 'pentagon_diamond')) > 0


def open_pentagon(faces, letters):
    """Color the sides between the faces a, b, c, d, leaving out those of the pentagon marked with a dash.

    Return the state, the sides and the corners of that pentagon.
    """
    initial, beside = WaveState.from_faces(faces), defaultdict(list)
    for letter, face in zip(letters, initial.g_faces):
        for dart in face:
            beside[abs(dart)].append('abcd'.find(letter))
    assert len(letters) == len(faces) and all(first != second for first, second in beside.values())
    index = letters.index('-')
    region = {abs(dart) for dart in initial.g_faces[index]}
    colors = {edge: VALID_COLORS[(first ^ second) - 1] for edge, (first, second) in beside.items() if edge not in region}
    return TaitState(initial.edges, colors), region, [u for u, _ in faces[index]]


def numbered(colors, edges):
    """List the colors of some edges, numbered in the order in which they appear."""
    numbers = {}
    return tuple(numbers.setdefault(colors[edge], len(numbers)) for edge in edges)


def switched_colorings(state, edges):
    """Repeat every switch of a two-colored chain or cycle, and list the colorings up to the names of the colors."""
    found, pending = set(), [numbered(state.colors, edges)]
    while pending:
        coloring = pending.pop()
        if coloring not in found:
            found.add(coloring)
            colors = dict(zip(edges, coloring))
            for pair in combinations(range(3), 2):
                chains = nx.Graph([state.ends[edge] for edge in edges if colors[edge] in pair])
                for chain in nx.connected_components(chains):
                    switched = {edge: sum(pair) - colors[edge] for edge in edges
                                if colors[edge] in pair and state.ends[edge][0] in chain}
                    pending.append(numbered({**colors, **switched}, edges))
    return found


def fits_pentagon(word):
    """Try every coloring of the sides of a pentagon with these colors on its outgoing edges."""
    return any(all({sides[i - 1], sides[i], word[i]} == {0, 1, 2} for i in range(5)) for sides in product(range(3), repeat=5))


def fits_smaller_map(word):
    """Do the same after deleting the first side. The sides next to it then continue the outgoing edges at its ends."""
    return any({word[1], first, word[2]} == {first, second, word[3]} == {second, word[0], word[4]} == {0, 1, 2}
               for first, second in product(range(3), repeat=2))


def test_inner_switch_leaves_the_closed_orbit_of_three_five_rings():
    # reconstruction_from_even_waves-v4.md, section 5: rings o, r, s of five
    # vertices, a center z and an outer vertex x of degree five. The colors at
    # time zero follow the blocks c, b, d that begin at the listed instants.
    starts = {('o', 0): (0, 5, 10, 15), ('r', 0): (1, 4, 8, 11, 14, 18), ('s', 0): (2, 5, 9, 15, 19), ('z', 0): (0, 4, 8, 12, 16)}

    def color(ring, i):
        begin = {(value + 12 * i) % 20 for value in starts[ring, 0]}
        return next((name for delay, name in enumerate('cbd') if -delay % 20 in begin), 'a')

    names = [(ring, i) for ring in 'ors' for i in range(5)] + [('z', 0), ('x', 0)]
    around = {('z', 0): [('s', i) for i in range(5)], ('x', 0): [('o', -i % 5) for i in range(5)]}
    for i in range(5):
        before, after = (i - 1) % 5, (i + 1) % 5
        around['o', i] = [('x', 0), ('o', after), ('r', i), ('r', before), ('o', before)]
        around['r', i] = [('o', i), ('o', after), ('r', after), ('s', i), ('s', before), ('r', before)]
        around['s', i] = [('r', i), ('r', after), ('s', after), ('z', 0), ('s', before)]
    faces = faces_from_rotation([[names.index(y) for y in around[x]] for x in names])
    assert sorted(map(len, faces)) == [5] * 12 + [6] * 5

    state, region, vertices = open_pentagon(faces, ''.join(color(*name) for name in names[:-1]) + '-')
    colors, outgoing = dict(state.colors), state._terminals(vertices, region)
    assert state._rotate(region, vertices) == (False, 20)
    assert state.colors == colors
    # All the switches together reach 100 colorings, and 40 of them extend to the pentagon.
    found = switched_colorings(state, outgoing + sorted(set(colors) - set(outgoing)))
    assert Counter(fits_pentagon(coloring[:5]) for coloring in found) == {True: 40, False: 60}
    # Section 5 also shows that one inner switch leaves this orbit.
    assert state.insert_on_pentagon(region, vertices) == 'inner_switch'
    assert is_well_colored(reduce_to_theta(faces).initial.graph(state.colors))


def test_no_sequence_of_switches_frees_a_pentagon_of_the_map_with_87_faces():
    # reducible_first_even_waves-v1.md, Proposition 6 and the remarks after it.
    state, region, vertices = open_pentagon(MAPS['blocked pentagon 87'](), BLOCKED_87)
    colors, outgoing = dict(state.colors), state._terminals(vertices, region)
    edges = outgoing + sorted(set(colors) - set(outgoing))

    found = switched_colorings(state, edges)
    words = Counter(coloring[:5] for coloring in found)
    # The two single colors are never on adjacent edges. Each of the other five pairs has them four times.
    assert words == dict.fromkeys([(0, 1, 2, 1, 1), (0, 1, 1, 2, 1), (0, 1, 0, 2, 0), (0, 1, 0, 0, 2), (0, 0, 1, 0, 2)], 4)
    assert not any(map(fits_pentagon, words))
    # Whichever side is deleted, 12 of these 20 colorings come from the smaller map.
    for i in range(5):
        assert sum(count for word, count in words.items() if fits_smaller_map(word[i:] + word[:i])) == 12

    # The rotation goes through all of them. One in two has an inner cycle, which only leads ten steps further.
    orbit, inner, fixed = [], [], state._singles(outgoing)[1]
    for step in range(20):
        orbit.append(numbered(state.colors, edges))
        for path, pair in state._inner_cycles(vertices):
            state._flip(path, pair)
            inner.append((step, numbered(state.colors, edges)))
            state._flip(path, pair)
        fixed, *_ = state._move_single(vertices, outgoing, fixed)
    assert set(orbit) == found and state.colors == colors
    assert [(step, orbit.index(coloring)) for step, coloring in inner] == [(step, (step + 10) % 20) for step in range(0, 20, 2)]

    assert state._rotate(region, vertices) == (False, 20)
    assert state.insert_on_pentagon(region, vertices) is None
    assert state.colors == colors


def test_faces_of_the_map_with_87_faces_used_by_corollary_8():
    faces = MAPS['blocked pentagon 87']()
    state = WaveState.from_faces(faces)
    assert Counter(map(len, faces)) == {5: 44, 6: 26, 7: 8, 8: 5, 9: 2, 10: 2}
    assert find_splitting_cut(state) is None

    face_of = {dart: i for i, face in enumerate(state.g_faces) for dart in face}
    around = [[face_of[-dart] for dart in face] for face in state.g_faces]
    p, (n, b, _, _, a) = 0, around[0]
    c = around[a][2]
    assert [len(faces[i]) for i in around[p]] == [9, 6, 9, 7, 5]
    assert [len(faces[i]) for i in around[a]] == [7, 5, 6, 9, 5] and around[a][3:] == [n, p]
    # The proof lengthens C and all the pentagons except P and A, at a vertex outside P, A, N and B.
    corners = [{u for u, _ in face} for face in faces]
    longer = {i for i, face in enumerate(faces) if len(face) == 5} - {p, a} | {c}
    assert all(corners[i] - corners[p] - corners[a] - corners[n] - corners[b] for i in longer)


def test_s10_meets_only_diamonds_on_the_map_with_87_faces():
    stats = {}
    reduce_to_theta_reducible_first(MAPS['blocked pentagon 87'](), stats)

    # Without other pentagon steps the reconstruction cannot stop, by Corollary 5.
    assert stats['SELECT-S10-DIAMOND'] == 4 and not any('F5' in name for name in stats)


@pytest.mark.parametrize('name', ['random 60', 'random 150', 'digons', 'two-edge cut', 'inner switch 27'])
def test_study_repeats_the_production_trace_and_coloring(name):
    faces = MAPS[name]()
    result = reduce_to_theta_reducible_first(faces)
    study = reduce_map(faces)

    assert [(move.selected[0], move.removed_edges, [record for record, _ in move.created]) for move in result.moves] == [
        (step[1], step[2], [record for record, _ in step[3]]) for step in study.steps]
    state, blocked = color_map(study)
    assert blocked is None
    assert sorted(state.colors.items()) == sorted(reconstruct_tait_reducible_first(result)['edge_colors'])


def test_s10_cli_exports_the_colored_map_and_the_trace(tmp_path):
    prefix = tmp_path / 's10'
    run = subprocess.run([sys.executable, '4ct.py', '-s10', '-p', 'examples/planar/waterworld-8.planar', '-o', str(prefix)],
                         cwd=CT, capture_output=True, text=True, check=True)

    output = run.stdout + run.stderr
    assert 'S10 Tait reconstruction: SUCCESS (14/14 moves restored)' in output
    assert output.count(' - S10 step ') == 14
    assert 'Stats: F# = {2: 3}' in output and 'Stats: S10-REBUILD-TRIANGLE-DIRECT = 5' in output
    # The final block of statistics closes the run, after the exports.
    assert output.index('S10 trace saved') < output.index('BEGIN: Print stats') < output.index('END: Print stats')
    report = json.loads(Path(f'{prefix}.report.json').read_text(encoding='utf-8'))
    assert report['reconstruction'] == 'SUCCESS' and report['wave_mode'] == 'reducible_first'
    assert sum(report['reconstruction_details']['rules'].values()) >= 14
    colored = json.loads(Path(f'{prefix}.colored.planar').read_text(encoding='utf-8'))
    assert [[edge[:2] for edge in face] for face in colored] == [[list(edge) for edge in face] for face in MAPS['waterworld-8']()]
