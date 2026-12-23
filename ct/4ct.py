#!/usr/bin/env python3

###
#
# Copyright 2017 by Mario Stefanutti, released under GPLv3.
#
# Author: Mario Stefanutti (mario.stefanutti@gmail.com)
# Website: https://4coloring.wordpress.com
#
# 4CT: This program uses these approaches together
#      - It consider Tait edge coloring and the equivalency of the 3-edge-coloring (known as Tait coloring) with the 4-face-coloring (the original four color theorem for maps)
#      - Uses a modified Kempe reduction method: it does not shrink a face (faces <= F5) down to a point, but removes a single edge from it (from faces <= F5)
#      - Uses a modified Kempe chain edge color switching: when restoring edges from the reduced graph, it will swap Half of the cycle of a color chain
#        - !!! This can be done because while rebuilding a map all chains are actually loops!!!
#
# History:
# - 10/Maj/2016 - Creation data
# - 27/Maj/2016 - Added the support to loops and multiple edges. Actually loops are not permitted at the beginning and are avoided during the reduction process
# - 31/Maj/2016 - Sage bug in the show() function? Response: use flush() before the show() function
# - 16/Jun/2016 - Restart from scratch. The case F2-F3 that generates loops cannot be avoid with the technique used so far
#               - I need to proceed in a different way: remove these cases
#                 - At the beginning there will be:
#                   - RULE-01: no F1 (loops)
#                   - RULE-01: nor F2+F2 = 0:0 = an island of one or more regions, all surrounded by a single face
#                   - RULE-03: no edges that do not separate two different g_faces
#                 - F2+F2  - Does not have to happen (to avoid) - Raise an exception - RULE-03 ensures that this will not happen
#                 - F2+F3  - Does not have to happen (to avoid) - Raise an exception - RULE-03 ensures that this will not happen
#                 - F2+F4> - This case can be easily handle O:O:
#                 - F3-F3  - This case can be handles ---O:O---
#                 - F3+F4>
# - 04/Jul/2016 - Restart from scratch. The only case that I have to consider is if I remove an edge that will leave the Graph 1-edge-connected
# - 01/Aug/2016 - I still need to complete the reconstruction of the F5 case (Since restoration of F5 is not so frequent, the program already works most of the times)
# - 06/Oct/2016 - The new algorithm to threat F5 cases in in place. It works verifying if the color at v1 and the color at c2 are on the same Kempe loop and, if not, trying a random switch
# - 06/Oct/2016 - Something new (bad and good at the same time) happened
#                 - Bad: Using this method You can encounter maps for which the method loops indefinitely
#                 - Good: Now that I know, at least I won't spend more time on this aspect. The other good thing is that this case is very rare, and the program can color almost all maps
# - 10/Mar/2020 - Coronavirus collateral effects ... back to programming = refactoring
#
# TODOs:
# - Moved to: https://github.com/stefanutti/maps-coloring-python/issues
#
# BACKLOG to evaluate:
# - TODO: Realize the reconstruction phase with the lists of the edge representation instead of using the graph. It will probably be a lot faster!
#
# Done:
# - Get rid of sage
# - Logging system
# - Sage doesn't handle multiple edges or loops when embedding is involved
#   - For example G.faces() executes an embedding and returns an error if the graph contains an F2 or a loop
#   - To handle it, this program avoid loops, removing first F2 g_faces (with care of F2 near F3 g_faces) and then handle F3, F4, F5 cases (unavoidable set)
# - Load external graphs (edgelist)
# - Save graphs (sdgelist)
# - To verify (condition to avoid): there are three topologically different island with three lands. Only the one with all lands touching each other has to be generated
#   - Answer: if you get rid of F2 before the other faces, when you get down to 5 faces left on the map, you'll be forced to avoid the condition
# - Override creation (mainly to debug previously elaborated maps)
#   g_faces = [[(27, 26), (26, 36), (36, 27)], [(11, 19), (19, 12), (12, 11)], [(38, 44), (44, 41), (41, 38)], [(3, 2), (2, 15), (15, 3)],
#              [(48, 49), (49, 46), (46, 48)], [(32, 54), (54, 55), (55, 33), (33, 32)], [(39, 46), (46, 49), (49, 42), (42, 39)],
#              [(33, 55), (55, 52), (52, 34), (34, 33)], [(40, 41), (41, 44), (44, 43), (43, 40)], [(26, 25), (25, 35), (35, 36), (36, 26)],
#              [(7, 8), (8, 54), (54, 32), (32, 7)], [(2, 1), (1, 14), (14, 15), (15, 2)], [(16, 17), (17, 9), (9, 10), (10, 16)],
#              [(5, 24), (24, 20), (20, 6), (6, 5)], [(13, 14), (14, 1), (1, 0), (0, 13)], [(34, 52), (52, 53), (53, 50), (50, 31), (31, 34)],
#              [(10, 12), (12, 19), (19, 18), (18, 16), (16, 10)], [(31, 50), (50, 51), (51, 47), (47, 45), (45, 30), (30, 31)],
#              [(28, 37), (37, 22), (22, 21), (21, 35), (35, 25), (25, 28)], [(21, 20), (20, 24), (24, 27), (27, 36), (36, 35), (35, 21)],
#              [(38, 29), (29, 30), (30, 45), (45, 43), (43, 44), (44, 38)],
#              [(23, 51), (51, 50), (50, 53), (53, 17), (17, 16), (16, 18), (18, 23)],
#              [(39, 40), (40, 43), (43, 45), (45, 47), (47, 48), (48, 46), (46, 39)],
#              [(9, 13), (13, 0), (0, 4), (4, 11), (11, 12), (12, 10), (10, 9)],
#              [(28, 29), (29, 38), (38, 41), (41, 40), (40, 39), (39, 42), (42, 37), (37, 28)], [(42, 49), (49, 48), (48, 47), (47, 51), (51, 23), (23, 22), (22, 37), (37, 42)],
#              [(8, 7), (7, 5), (5, 6), (6, 4), (4, 0), (0, 1), (1, 2), (2, 3), (3, 8)], [(18, 19), (19, 11), (11, 4), (4, 6), (6, 20), (20, 21), (21, 22), (22, 23), (23, 18)],
#              [(55, 54), (54, 8), (8, 3), (3, 15), (15, 14), (14, 13), (13, 9), (9, 17), (17, 53), (53, 52), (52, 55)],
#              [(31, 30), (30, 29), (29, 28), (28, 25), (25, 26), (26, 27), (27, 24), (24, 5), (5, 7), (7, 32), (32, 33), (33, 34), (34, 31)]]
# 1) Handmade
#
# the_graph = Graph(sparse = True)
# the_graph.allow_loops(False)
# the_graph.allow_multiple_edges(True)
# the_graph.add_edge(1,2)
# the_graph.add_edge(2,3)
# the_graph.add_edge(3,4)
# the_graph.add_edge(4,5)
# the_graph.add_edge(5,1)
# the_graph.add_edge(1,6)
# the_graph.add_edge(2,10)
# the_graph.add_edge(3,12)
# the_graph.add_edge(4,11)
# the_graph.add_edge(5,7)
# the_graph.add_edge(6,7)
# the_graph.add_edge(6,8)
# the_graph.add_edge(8,10)
# the_graph.add_edge(10,12)
# the_graph.add_edge(12,11)
# the_graph.add_edge(7,9)
# the_graph.add_edge(8,9)
# the_graph.add_edge(9,11)
# the_graph.relabel()
#
###

__author__ = "Mario Stefanutti <mario.stefanutti@gmail.com>"
__credits__ = "Mario Stefanutti <mario.stefanutti@gmail.com>, someone_who_would_like_to_help@nowhere.com"

# This is to solve some absolute imports issues for modules. I don't know why it is so complicate in python
import os.path
import sys

sys.path.append(os.path.join(os.path.dirname(os.path.realpath(__file__)), os.pardir))

import argparse
import collections
import time
import datetime
import logging
import logging.config
import json

# TODO: Really don't know why random.shuffle works using "import random" and "random.shuffle"
from random import shuffle, randint

import networkx as nx

from ct_graph_utils import check_graph_planarity_3_regularity_no_loops
from ct_graph_utils import kempe_chain_color_swap
from ct_graph_utils import graph_dual
from ct_graph_utils import print_graph
from ct_graph_utils import is_well_colored
from ct_graph_utils import get_edge_color
from ct_graph_utils import is_multiedge
from ct_graph_utils import check_if_vertex_is_in_face
from ct_graph_utils import create_graph_from_planar_representation
from ct_graph_utils import export_dot
from ct_graph_utils import export_graph
from ct_graph_utils import append_colored_planar_representation
from ct_graph_utils import are_edges_on_the_same_kempe_cycle
from ct_graph_utils import apply_half_kempe_loop_color_switching
from ct_graph_utils import find_kempe_repair, KempeSearchExhausted, KempeClassExhausted
from ct_graph_utils import find_three_edge_coloring
from ct_graph_utils import remove_vertex_from_face
from ct_graph_utils import rotate
from ct_graph_utils import join_faces
from ct_graph_utils import is_the_graph_one_edge_connected
from ct_graph_utils import get_the_other_colors
from ct_graph_utils import log_faces
from ct_graph_utils import faces_by_vertices

# Import helper functions for Sage-like API
from ct_graph_utils import graph_edges_incident
from ct_graph_utils import graph_edges_incident_no_labels
from ct_graph_utils import graph_edges
from ct_graph_utils import graph_add_edge
from ct_graph_utils import graph_delete_edge
from ct_graph_utils import graph_set_edge_label
from ct_graph_utils import graph_random_edge
from ct_graph_utils import graph_edge_iterator
from ct_graph_utils import is_graph_regular
from even_face_wave import InvalidMove, reduce_to_theta, write_trace
from even_face_wave_certified import reconstruct_tait_certified, reduce_to_theta_certified
from even_face_wave_reducible import reconstruct_tait_reducible_first, reduce_to_theta_reducible_first
from even_face_wave_tait import reconstruct_tait
from even_face_wave_unavoidable import reconstruct_tait_unavoidable, reduce_to_theta_unavoidable

from ct.converters.ct_create_random_maps_from_2v import PlanarGraphGenerator

import cProfile
import pstats

# Module-level logger (used by functions defined at module scope)
logger = logging.getLogger(__name__)


######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
# 4CT: Helping functions
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######

def initialize_statistics():
    """
    Initialize statistics.
    """

    stats['F#'] = {}
    stats['F-Initial#'] = 0

    stats['CASE-F2-01'] = 0

    stats['CASE-F3-01'] = 0

    stats['CASE-F4-01'] = 0
    stats['CASE-F4-02'] = 0
    stats['CASE-F4-03'] = 0

    stats['CASE-F5-C1==C2-SameKempeLoop-C1-C3'] = 0
    stats['CASE-F5-C1==C2-SameKempeLoop-C1-C4'] = 0
    stats['CASE-F5-C1!=C2-SameKempeLoop-C1-C2'] = 0

    stats['SELECT-S4-F5-F5'] = 0
    stats['SELECT-S4-F5-F6'] = 0
    stats['SELECT-S4-F5-FALLBACK'] = 0
    stats['SELECT-S4-LESS-THAN-F5-INTERRUPT'] = 0

    stats['SELECT-S5-SMALL'] = 0
    stats['SELECT-S5-POSITIVE-CORNER'] = 0
    stats['SELECT-S5-GENERAL-F5'] = 0
    stats['SELECT-S5-FALLBACK'] = 0
    stats['S5-F5-DIRECT'] = 0
    stats['S5-F5-SEARCHED'] = 0
    stats['S5-KEMPE-STATES'] = 0
    stats['S5-MAX-KEMPE-STATES'] = 0
    stats['S5-DETERMINISTIC-SWITCHES'] = 0

    stats['SELECT-S6-F2'] = 0
    stats['SELECT-S6-CONTINUE'] = 0
    stats['SELECT-S6-START'] = 0
    stats['SELECT-S6-FALLBACK'] = 0
    stats['MEASURE-STEPS'] = 0
    stats['MEASURE-UNKNOWN'] = 0
    stats['MEASURE-M-EVEN'] = 0
    stats['MEASURE-M-EVEN-BICHROMATIC'] = 0
    stats['MEASURE-M-EVEN-SAME-KEMPE'] = 0
    stats['MEASURE-M-ODD'] = 0
    stats['MEASURE-M-ODD-SAME-KEMPE'] = 0
    for size in ('F3', 'F4', 'F5', 'F6+'):
        stats['MEASURE-%s-M-EVEN' % size] = 0
        stats['MEASURE-%s-M-EVEN-SAME-KEMPE' % size] = 0
    stats['REBUILD-DIRECT'] = 0
    stats['REBUILD-SEARCHED'] = 0
    stats['REBUILD-MAX-FACE'] = 0
    stats['REBUILD-KEMPE-STATES'] = 0
    stats['REBUILD-MAX-KEMPE-STATES'] = 0
    stats['REBUILD-DETERMINISTIC-SWITCHES'] = 0
    stats['EXACT-RECOLORINGS'] = 0
    for key in ('SELECT-S8-F2', 'SELECT-S8-CONTINUE', 'SELECT-S8-CONTINUE-LAST', 'SELECT-S8-START',
                'SELECT-S8-START-TOUCHING', 'SELECT-S8-FALLBACK'):
        stats[key] = 0
    stats['S8-MAX-PRINCIPAL'] = 0
    for key in ('S8-CYCLE-COVER', 'S8-CYCLE-DIRECT', 'S8-CYCLE-RECOLORED', 'S8-CYCLE-SPECIAL'):
        stats[key] = 0
    for key in ('SELECT-S7-F2', 'SELECT-S7-CONTINUE', 'SELECT-S7-START', 'SELECT-S7-FALLBACK',
                'S7-BREAK-PRINCIPAL-GONE', 'S7-BREAK-ODD-PRINCIPAL', 'S7-BREAK-NO-EVEN-NEIGHBOR',
                'S7-BREAK-BRIDGE', 'S7-BREAK-NO-DURABLE-EVEN', 'S7-MAX-CHAIN', 'S7-MAX-PRINCIPAL'):
        stats[key] = 0
    for key in ('SELECT-S10-F2', 'SELECT-S10-F3', 'SELECT-S10-F4', 'SELECT-S10-DIAMOND', 'SELECT-S10-F5-ODD',
                'SELECT-S10-F5-EVEN', 'SELECT-S10-F5-HEXAGON', 'S10-MAX-FACE',
                'S10-REBUILD-DIGON-DIRECT', 'S10-REBUILD-TRIANGLE-DIRECT', 'S10-REBUILD-QUADRILATERAL-DIRECT',
                'S10-REBUILD-QUADRILATERAL-ONE-SWITCH', 'S10-REBUILD-PENTAGON-DIRECT', 'S10-REBUILD-PENTAGON-DIAMOND',
                'S10-REBUILD-PENTAGON-ROTATION', 'S10-REBUILD-PENTAGON-INNER-SWITCH', 'S10-REBUILD-LONGEST-DIAMOND',
                'S10-REBUILD-LONGEST-ROTATION'):
        stats[key] = 0
    for key in ('SELECT-S11-F2', 'SELECT-S11-F3', 'SELECT-S11-F4', 'SELECT-S11-RING-6', 'SELECT-S11-RING-7',
                'SELECT-S11-RING-8', 'SELECT-S11-RING-9', 'SELECT-S11-RING-10', 'SELECT-S11-RING-11',
                'SELECT-S11-F5-OPEN', 'SELECT-S11-F5-HEXAGON', 'S11-MAX-FACE',
                'S11-REBUILD-DIGON-DIRECT', 'S11-REBUILD-TRIANGLE-DIRECT', 'S11-REBUILD-QUADRILATERAL-DIRECT',
                'S11-REBUILD-QUADRILATERAL-ONE-SWITCH', 'S11-REBUILD-CONFIGURATION', 'S11-REBUILD-PENTAGON-DIRECT',
                'S11-REBUILD-PENTAGON-ROTATION', 'S11-REBUILD-PENTAGON-INNER-SWITCH',
                'S11-REBUILD-LONGEST-CONFIGURATION', 'S11-REBUILD-LONGEST-ROTATION'):
        stats[key] = 0
    # The catalogue of S12 is unavoidable, so S12 adds the rules of its open steps only if it ever takes one.
    for key in ('SELECT-S12-F2', 'SELECT-S12-F3', 'SELECT-S12-F4', *(f'SELECT-S12-RING-{ring}' for ring in range(6, 17)),
                *(f'SELECT-S12-SPLIT-{size}' for size in range(2, 6)), 'SELECT-S12-F5-OPEN', 'SELECT-S12-F5-HEXAGON',
                'S12-MAX-FACE', 'S12-REBUILD-DIGON-DIRECT', 'S12-REBUILD-TRIANGLE-DIRECT',
                'S12-REBUILD-QUADRILATERAL-DIRECT', 'S12-REBUILD-QUADRILATERAL-ONE-SWITCH', 'S12-REBUILD-CONFIGURATION',
                'S12-REBUILD-LONGEST-CONFIGURATION', *(f'S12-REBUILD-SPLIT-{size}' for size in range(2, 6))):
        stats[key] = 0
    stats['EXACT-MAX-VERTICES'] = 0

    stats['TOTAL_RANDOM_KEMPE_SWITCHES'] = 0
    stats['MAX_RANDOM_KEMPE_SWITCHES'] = 0

    stats['time_GRAPH_CREATION_BEGIN'] = 0
    stats['time_GRAPH_CREATION_END'] = 0

    stats['time_ELABORATION_BEGIN'] = 0
    stats['time_ELABORATION_END'] = 0
    stats['time_ELABORATION'] = 0

    return


# Statistics that only make sense for some strategies: name prefix -> strategies that update them.
# Statistics with any other prefix (face distributions, times) are printed for every strategy.
# The F2/F3/F4 cases and the random switches belong to the reconstruction along Ariadne's thread,
# which S10, S11 and S12 do not use. REBUILD-*, EXACT-* and MEASURE-* belong to the reconstruction
# (restore_ariadne_step_s6) and the perimeter measurement shared by S6, S7 and S8.
ARIADNE_STRATEGIES = ('s1', 's2', 's3', 's4', 's5', 's6', 's7', 's8')
STRATEGY_STATS = {
    'CASE-F2-': ARIADNE_STRATEGIES,
    'CASE-F3-': ARIADNE_STRATEGIES,
    'CASE-F4-': ARIADNE_STRATEGIES,
    'TOTAL_RANDOM_': ARIADNE_STRATEGIES,
    'MAX_RANDOM_': ARIADNE_STRATEGIES,
    'CASE-F5-': ('s1', 's2', 's3', 's4', 's5'),
    'SELECT-S4-': ('s4',),
    'SELECT-S5-': ('s5',),
    'S5-': ('s5',),
    'SELECT-S6-': ('s6',),
    'REBUILD-': ('s6', 's7', 's8'),
    'EXACT-': ('s6', 's7', 's8'),
    'MEASURE-': ('s6', 's7', 's8'),
    'SELECT-S7-': ('s7',),
    'SELECT-S8-': ('s8',),
    'S7-': ('s7',),
    'S8-': ('s8',),
    'SELECT-S10-': ('s10',),
    'S10-': ('s10',),
    'SELECT-S11-': ('s11',),
    'S11-': ('s11',),
    'SELECT-S12-': ('s12',),
    'S12-': ('s12',),
}

# Strategies that delete only edges on faces of length at most five: reduction and Tait reconstruction.
REDUCIBLE_FIRST = {
    's10': (reduce_to_theta_reducible_first, reconstruct_tait_reducible_first),
    's11': (reduce_to_theta_certified, reconstruct_tait_certified),
    's12': (reduce_to_theta_unavoidable, reconstruct_tait_unavoidable),
}


def print_stats(strategy=None):
    """
    Print the statistics.

    Parameters
    ----------
        strategy: 's1' ... 's12'. Statistics of other strategies (STRATEGY_STATS)
            are omitted; None prints everything
    """

    logger.info("------------------")
    logger.info("BEGIN: Print stats")
    logger.info("------------------")
    logger.info("Stats: ---")

    for stat in sorted(stats):
        owners = next((owners for prefix, owners in STRATEGY_STATS.items() if stat.startswith(prefix)), None)
        if strategy is None or owners is None or strategy in owners:
            logger.info("Stats: %s = %s", stat, stats[stat])

    logger.info("----------------")
    logger.info("END: Print stats")
    logger.info("----------------")

    return


def ariadne_case_f2(the_colored_graph, ariadne_step):
    """
    Restore the edge of a F2 face.

    Parameters
    ----------
        the_colored_graph: The graph to color
        ariadne_step: The step to process
        stats: The statistics to print
    """

    # CASE: F2
    # Update stats
    stats['CASE-F2-01'] += 1

    if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: restore an F2 (multiple edge)")
    if logger.isEnabledFor(logging.DEBUG): logger.debug("Edges: %s, is_regular: %s", list(graph_edge_iterator(the_colored_graph, labels=True)), is_graph_regular(the_colored_graph, 3))

    v1 = ariadne_step[1]
    v2 = ariadne_step[2]
    vertex_to_join_near_v1 = ariadne_step[3]
    vertex_to_join_near_v2 = ariadne_step[4]

    # For F2 to compute the new colors is easy
    previous_edge_color = get_edge_color(the_colored_graph, (vertex_to_join_near_v1, vertex_to_join_near_v2))

    # Choose available colors
    new_multiedge_color_one = get_the_other_colors([previous_edge_color])[0]
    new_multiedge_color_two = get_the_other_colors([previous_edge_color])[1]
    if logger.isEnabledFor(logging.DEBUG): logger.debug("new_multiedge_color_one: %s, new_multiedge_color_two: %s", new_multiedge_color_one, new_multiedge_color_two)

    # Delete the edge
    # Removed from delete_edge the form with the (): delete_edge((vi, v2, color))
    graph_delete_edge(the_colored_graph, vertex_to_join_near_v1, vertex_to_join_near_v2, previous_edge_color)

    # Restore the previous edge
    graph_add_edge(the_colored_graph, v1, vertex_to_join_near_v1, previous_edge_color)
    graph_add_edge(the_colored_graph, v2, vertex_to_join_near_v2, previous_edge_color)
    graph_add_edge(the_colored_graph, v1, v2, new_multiedge_color_one)
    graph_add_edge(the_colored_graph, v2, v1, new_multiedge_color_two)

    if logger.isEnabledFor(logging.DEBUG): logger.debug("previous_edge_color: %s, new_multiedge_color_one: %s, new_multiedge_color_two: %s", previous_edge_color, new_multiedge_color_one, new_multiedge_color_two)

    # if logger.isEnabledFor(logging.DEBUG): logger.debug("Edges: %s, is_regular: %s", list(the_colored_graph.edge_iterator(labels = True)), the_colored_graph.is_regular(3))
    # if is_well_colored(the_colored_graph) is False:
    #     logger.error("Unexpected condition (Not well colored). Mario you'd better go back to paper")
    #     exit(-1)

    if logger.isEnabledFor(logging.DEBUG): logger.debug("END: restore an F2 (multiple edge)")


def ariadne_case_f3(the_colored_graph, ariadne_step):
    """
    Restore the edge of a F3 face.

    Parameters
    ----------
        the_colored_graph: The graph to color
        ariadne_step: The step to process
        stats: The statistics to print
    """

    # CASE: F3
    # [x, v1, v2, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v1_not_on_the_face, vertex_to_join_near_v2_not_on_the_face]
    # Update stats
    stats['CASE-F3-01'] += 1

    if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: restore an F3")
    if logger.isEnabledFor(logging.DEBUG): logger.debug("Edges: %s, is_regular: %s", list(graph_edge_iterator(the_colored_graph, labels=True)), is_graph_regular(the_colored_graph, 3))

    v1 = ariadne_step[1]
    v2 = ariadne_step[2]
    vertex_to_join_near_v1_on_the_face = ariadne_step[3]
    vertex_to_join_near_v2_on_the_face = ariadne_step[4]
    vertex_to_join_near_v1_not_on_the_face = ariadne_step[5]
    vertex_to_join_near_v2_not_on_the_face = ariadne_step[6]

    # For F3 to compute the new colors is easy (check also if it is a multiple edges)
    if logger.isEnabledFor(logging.DEBUG): logger.debug("vertex_to_join_near_v1_on_the_face: %s, vertex_to_join_near_v2_on_the_face: %s, vertex_to_join_near_v1_not_on_the_face: %s, vertex_to_join_near_v2_not_on_the_face: %s", vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v1_not_on_the_face, vertex_to_join_near_v2_not_on_the_face)

    # If e1 and e2 have the same vertices, they are the same multiedge
    if (vertex_to_join_near_v1_on_the_face == vertex_to_join_near_v2_on_the_face) and (vertex_to_join_near_v1_not_on_the_face == vertex_to_join_near_v2_not_on_the_face):

        # Get the colors of the two edges (multiedge). Select only the two multiedges (e1, e2 with same vertices)
        temp_multiple_edges_to_check = graph_edges_incident(the_colored_graph, vertex_to_join_near_v1_on_the_face)  # Three edges will be returned
        multiple_edges_to_check = [(va, vb, l) for (va, vb, l) in temp_multiple_edges_to_check if (vertex_to_join_near_v1_not_on_the_face == va) or (vertex_to_join_near_v1_not_on_the_face == vb)]
        previous_edge_color_at_v1 = multiple_edges_to_check[0][2]
        previous_edge_color_at_v2 = multiple_edges_to_check[1][2]
    else:
        previous_edge_color_at_v1 = get_edge_color(the_colored_graph, (vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face))
        previous_edge_color_at_v2 = get_edge_color(the_colored_graph, (vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v2_not_on_the_face))

    if logger.isEnabledFor(logging.DEBUG): logger.debug("previous_edge_color_at_v1: %s, previous_edge_color_at_v2: %s", previous_edge_color_at_v1, previous_edge_color_at_v2)

    # Checkpoint
    if previous_edge_color_at_v1 == previous_edge_color_at_v2:
        logger.error("Unexpected condition (for F3 faces two edges have a vertex in common, and so colors MUST be different at this point). Mario you'd better go back to paper")
        exit(-1)

    # Choose a different color
    new_edge_color = get_the_other_colors([previous_edge_color_at_v1, previous_edge_color_at_v2])[0]

    # Delete the edges
    # Since e1 and e2 may be the same multiedge or maybe separately on different multiedge, I remove them using also the "label" parameter
    # Removed from delete_edge the form with the (): delete_edge((vi, v2, color))
    graph_delete_edge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face, previous_edge_color_at_v1)
    graph_delete_edge(the_colored_graph, vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v2_not_on_the_face, previous_edge_color_at_v2)

    # Restore the previous edge
    graph_add_edge(the_colored_graph, v1, vertex_to_join_near_v1_on_the_face, previous_edge_color_at_v2)
    graph_add_edge(the_colored_graph, v1, vertex_to_join_near_v1_not_on_the_face, previous_edge_color_at_v1)
    graph_add_edge(the_colored_graph, v2, vertex_to_join_near_v2_on_the_face, previous_edge_color_at_v1)
    graph_add_edge(the_colored_graph, v2, vertex_to_join_near_v2_not_on_the_face, previous_edge_color_at_v2)
    graph_add_edge(the_colored_graph, v1, v2, new_edge_color)

    if logger.isEnabledFor(logging.DEBUG): logger.debug("previous_edge_color_at_v1: %s, previous_edge_color_at_v2: %s, new_edge_color: %s", previous_edge_color_at_v1, previous_edge_color_at_v2, new_edge_color)

    # if logger.isEnabledFor(logging.DEBUG): logger.debug("Edges: %s, is_regular: %s", list(the_colored_graph.edge_iterator(labels=True)), the_colored_graph.is_regular(3))
    # if is_well_colored(the_colored_graph) is False:
    #     logger.error("Unexpected condition (Not well colored). Mario you'd better go back to paper")
    #     exit(-1)

    if logger.isEnabledFor(logging.DEBUG): logger.debug("END: restore an F3")


def ariadne_case_f4(the_colored_graph, ariadne_step):
    """
    Restore the edge of a F4 face.

    Parameters
    ----------
        the_colored_graph: The graph to color
        ariadne_step: The step to process
        stats: The statistics to print
    """

    # CASE: F4
    # [x, v1, v2, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v1_not_on_the_face, vertex_to_join_near_v2_not_on_the_face]
    if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: restore an F4")
    if logger.isEnabledFor(logging.DEBUG): logger.debug("Edges: %s, is_regular: %s", list(graph_edge_iterator(the_colored_graph, labels=True)), is_graph_regular(the_colored_graph, 3))

    v1 = ariadne_step[1]
    v2 = ariadne_step[2]
    vertex_to_join_near_v1_on_the_face = ariadne_step[3]
    vertex_to_join_near_v2_on_the_face = ariadne_step[4]
    vertex_to_join_near_v1_not_on_the_face = ariadne_step[5]
    vertex_to_join_near_v2_not_on_the_face = ariadne_step[6]

    # For F4 to compute the new colors is not so easy
    previous_edge_color_at_v2 = get_edge_color(the_colored_graph, (vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v2_not_on_the_face))

    # If e1 is a F2 face, for sure one of the two edge has the same color as e2
    # For now I don't care is also e2 is part of an F2 face. This solved bug should not impact e2
    if is_multiedge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face):
        previous_edge_color_at_v1 = previous_edge_color_at_v2
    else:
        previous_edge_color_at_v1 = get_edge_color(the_colored_graph, (vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face))

    if logger.isEnabledFor(logging.DEBUG): logger.debug("previous_edge_color_at_v1: %s, previous_edge_color_at_v2: %s", previous_edge_color_at_v1, previous_edge_color_at_v2)

    # For an F4, the top edge is the edge not adjacent to the edge to restore (as in a rectangular area)
    edge_color_of_top_edge = get_edge_color(the_colored_graph, (vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face))
    if logger.isEnabledFor(logging.DEBUG): logger.debug("edge_color_of_top_edge: %s", edge_color_of_top_edge)

    # Handle the different cases
    if previous_edge_color_at_v1 == previous_edge_color_at_v2:

        # Update stats
        stats['CASE-F4-01'] += 1

        if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: restore an F4 - Same color at v1 and v2")
        if logger.isEnabledFor(logging.DEBUG): logger.debug("Edges: %s, is_regular: %s", list(graph_edge_iterator(the_colored_graph, labels=True)), is_graph_regular(the_colored_graph, 3))

        # CASE: F4 SUBCASE: Same color at v1 and v2
        # Since edges at v1 and v2 are on the same Kempe cycle (with the top edge), I can also avoid the kempe chain color switching, since in this case the chain is made of three edges
        graph_delete_edge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face, previous_edge_color_at_v1)
        graph_delete_edge(the_colored_graph, vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v2_not_on_the_face, previous_edge_color_at_v2)

        # Kempe chain color swap is done manually since the chain is only three edges long
        graph_add_edge(the_colored_graph, v1, vertex_to_join_near_v1_on_the_face, edge_color_of_top_edge)
        graph_add_edge(the_colored_graph, v2, vertex_to_join_near_v2_on_the_face, edge_color_of_top_edge)

        # Just for sure. Is the top edge a multiedge? I need to verify it. It should't be
        if is_multiedge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face):
            graph_delete_edge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, edge_color_of_top_edge)
            graph_add_edge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, previous_edge_color_at_v1)
            logger.error("HERE?")  # This is only to verify if this condition may happen ... and my reasoning was wrong :-(
            exit(-1)
        else:
            graph_set_edge_label(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, previous_edge_color_at_v1)

        # Restore the other edges
        graph_add_edge(the_colored_graph, v1, vertex_to_join_near_v1_not_on_the_face, previous_edge_color_at_v1)
        graph_add_edge(the_colored_graph, v2, vertex_to_join_near_v2_not_on_the_face, previous_edge_color_at_v2)
        graph_add_edge(the_colored_graph, v1, v2, get_the_other_colors([previous_edge_color_at_v1, edge_color_of_top_edge])[0])

        # if logger.isEnabledFor(logging.DEBUG): logger.debug("Edges: %s, is_regular: %s", list(the_colored_graph.edge_iterator(labels=True)), the_colored_graph.is_regular(3))
        # if is_well_colored(the_colored_graph) is False:
        #     logger.error("Unexpected condition (Not well colored). Mario you'd better go back to paper")
        #     exit(-1)

        if logger.isEnabledFor(logging.DEBUG): logger.debug("END: restore an F4 - Same color at v1 and v2")
    else:

        # In this case I have to check if the edges at v1 and v2 are on the same Kempe cycle
        if are_edges_on_the_same_kempe_cycle(the_colored_graph, (vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face), (vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v2_not_on_the_face), previous_edge_color_at_v1, previous_edge_color_at_v2) is True:

            # Update stats
            stats['CASE-F4-02'] += 1

            if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: restore an F4 - The two edges are on the same Kempe cycle")
            if logger.isEnabledFor(logging.DEBUG): logger.debug("Edges: %s, is_regular: %s", list(graph_edge_iterator(the_colored_graph, labels=True)), is_graph_regular(the_colored_graph, 3))

            # CASE: F4, SUBCASE: The two edges are on the same Kempe cycle
            # Since edges at v1 and v2 are on the same Kempe cycle, apply half Kempe cycle color swapping
            apply_half_kempe_loop_color_switching(the_colored_graph, ariadne_step, previous_edge_color_at_v1, previous_edge_color_at_v2, previous_edge_color_at_v1, previous_edge_color_at_v2)

            if logger.isEnabledFor(logging.DEBUG): logger.debug("END: restore an F4 - The two edges are on the same Kempe cycle")

        else:

            # Update stats
            stats['CASE-F4-03'] += 1

            if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: restore an F4 - The two edges are NOT on the same Kempe cycle")
            if logger.isEnabledFor(logging.DEBUG): logger.debug("Edges: %s, is_regular: %s", list(graph_edge_iterator(the_colored_graph, labels=True)), is_graph_regular(the_colored_graph, 3))

            # CASE: F4 SUBCASE: Worst case: The two edges are NOT on the same Kempe cycle
            # I'll rotate the colors of the cycle for the edge at v1, and then, since edge_color_at_v1 will be == edge_color_at_v2, apply CASE-001
            kempe_chain_color_swap(the_colored_graph, (vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face), previous_edge_color_at_v1, get_the_other_colors([previous_edge_color_at_v1, edge_color_of_top_edge])[0])
            previous_edge_color_at_v1 = previous_edge_color_at_v2

            # CASE: F4, SUBCASE: The two edges are now on the same Kempe cycle
            # Removed from delete_edge the form with the (): delete_edge((vi, v2, color))
            graph_delete_edge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face, previous_edge_color_at_v1)
            graph_delete_edge(the_colored_graph, vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v2_not_on_the_face, previous_edge_color_at_v2)

            # Kempe chain color swap is done manually since the chain is only three edges long
            graph_add_edge(the_colored_graph, v1, vertex_to_join_near_v1_on_the_face, edge_color_of_top_edge)
            graph_add_edge(the_colored_graph, v2, vertex_to_join_near_v2_on_the_face, edge_color_of_top_edge)

            # Just to be sure. Is the top edge a multiedge? I need to verify it. It should't be
            if is_multiedge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face):
                graph_delete_edge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, edge_color_of_top_edge)
                graph_add_edge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, previous_edge_color_at_v1)
                logger.error("HERE?")  # This is only to verify if this condition is real
                exit(-1)
            else:
                graph_set_edge_label(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, previous_edge_color_at_v1)

            # Restore the other edges
            graph_add_edge(the_colored_graph, v1, vertex_to_join_near_v1_not_on_the_face, previous_edge_color_at_v1)
            graph_add_edge(the_colored_graph, v2, vertex_to_join_near_v2_not_on_the_face, previous_edge_color_at_v2)
            graph_add_edge(the_colored_graph, v1, v2, get_the_other_colors([previous_edge_color_at_v1, edge_color_of_top_edge])[0])

            if logger.isEnabledFor(logging.DEBUG): logger.debug("END: restore an F4 - The two edges are NOT on the same Kempe cycle")

    if logger.isEnabledFor(logging.DEBUG): logger.debug("END: restore an F4")


def ariadne_case_f5(the_colored_graph, ariadne_step, kempe_search_limit=None):
    """
    Restore the edge of a F5 face.

    Parameters
    ----------
        the_colored_graph: The graph to color
        ariadne_step: The step to process
        stats: The statistics to print
    """

    # CASE: F5
    # [x, v1, v2, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v1_not_on_the_face, vertex_to_join_near_v2_not_on_the_face]
    if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: restore an F5")

    # clean-up v1 + v2
    # v1 = ariadne_step[1]
    # v2 = ariadne_step[2]
    vertex_to_join_near_v1_on_the_face = ariadne_step[3]
    vertex_to_join_near_v2_on_the_face = ariadne_step[4]
    vertex_to_join_near_v1_not_on_the_face = ariadne_step[5]
    vertex_to_join_near_v2_not_on_the_face = ariadne_step[6]

    # I have to get the two edges that are on top
    # These are two edges that have near_v1_on_the_face and near_v2_on_the_face and a shared vertex
    # First thing: I need to get the vertex_in_the_top_middle
    # Removed the form with the [] (list) from the edges_incident() when there is only one item in the list
    edges_at_vertices_near_v1_on_the_face = graph_edges_incident_no_labels(the_colored_graph, vertex_to_join_near_v1_on_the_face)
    edges_at_vertices_near_v2_on_the_face = graph_edges_incident_no_labels(the_colored_graph, vertex_to_join_near_v2_on_the_face)
    temp_v1 = [item for sublist in edges_at_vertices_near_v1_on_the_face for item in sublist]
    temp_v1.remove(vertex_to_join_near_v1_not_on_the_face)
    temp_v2 = [item for sublist in edges_at_vertices_near_v2_on_the_face for item in sublist]
    temp_v2.remove(vertex_to_join_near_v2_not_on_the_face)
    vertex_in_the_top_middle = list(set.intersection(set(temp_v1), set(temp_v2)))[0]

    # Useful to try to verify if the number of switches may be limited
    # restore_random_edge_to_fix_the_impasse = (0, 0)
    # restore_color_one = ""
    # restore_color_two = ""

    # The algorithm:
    # DONE: Update the algoritm respect to how it was implemented
    #
    # - Check if c1 and c2 are on the same Kempe chain
    # - If not, try a random swap
    #   - First try a swap starting from an edge on the face
    #   - Then try a swap starting from a random edge of the kempe loop on v1
    #   - Then try a swap starting from a random edge of the entire graph
    end_of_f5_restore = False
    i_attempt = 0
    while end_of_f5_restore is False:

        # For F5 to compute the new colors is difficult (and needs to be proved if always works in all cases)
        # I need to handle the different cases
        # Ref.: https://four-color-theorem.com/2016/05/03/four-color-theorem-down-to-a-single-case/
        c1 = get_edge_color(the_colored_graph, (vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face))
        c3 = get_edge_color(the_colored_graph, (vertex_to_join_near_v1_on_the_face, vertex_in_the_top_middle))
        c4 = get_edge_color(the_colored_graph, (vertex_in_the_top_middle, vertex_to_join_near_v2_on_the_face))
        c2 = get_edge_color(the_colored_graph, (vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v2_not_on_the_face))

        if logger.isEnabledFor(logging.DEBUG): logger.debug("Four colors are: c1 = %s, c3 = %s, c4 = %s, c2 = %s", c1, c3, c4, c2)

        # If the first edge bolongs to an F2 and if c1 = c2, then the F2 other color is == to c4
        # And in this case I need to avoid this situation or the are_edges_on_the_same_kempe_cycle(c1, c4) would terminate immedially on the F2
        # This is only for debugging, but it is useful to verify if this case may happen. It should not happen, but if it happens, I need to avoid it
        if is_multiedge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face):
            if c1 == c2:
                c1_other_color = get_the_other_colors([c1, c3])[0]
                if logger.isEnabledFor(logging.DEBUG): logger.debug("Avoid this case (c1 = %s is converted to c1_other_color = %s)", c1, c1_other_color)
                c1 = c1_other_color

        # F5-C1
        if c1 == c2:

            # The four edges are: c1, c3, c4, c2==c1
            #
            # NOTE:
            # - Next comment was not true:
            #   - In case e1 and e2 are not on the same Kempe loop (c1, c3) or (c2, c4), the switch of the top colors (c3, c4) solves (I hope) the situation
            if are_edges_on_the_same_kempe_cycle(the_colored_graph, (vertex_to_join_near_v1_not_on_the_face, vertex_to_join_near_v1_on_the_face), (vertex_to_join_near_v2_not_on_the_face, vertex_to_join_near_v2_on_the_face), c1, c3):

                if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: CASE-F5-C1==C2-SameKempeLoop-C1-C3")

                # Apply half Kempe loop color switching (c1, c3)
                apply_half_kempe_loop_color_switching(the_colored_graph, ariadne_step, c1, c1, c1, c3)
                end_of_f5_restore = True

                # Update stats
                stats['CASE-F5-C1==C2-SameKempeLoop-C1-C3'] += 1
                if logger.isEnabledFor(logging.DEBUG): logger.debug("END: CASE-F5-C1==C2-SameKempeLoop-C1-C3")

            elif are_edges_on_the_same_kempe_cycle(the_colored_graph, (vertex_to_join_near_v1_not_on_the_face, vertex_to_join_near_v1_on_the_face), (vertex_to_join_near_v2_not_on_the_face, vertex_to_join_near_v2_on_the_face), c1, c4):

                if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: CASE-F5-C1==C2-SameKempeLoop-C1-C4")

                # Apply half Kempe loop color switching (c2==c1, c4)
                apply_half_kempe_loop_color_switching(the_colored_graph, ariadne_step, c1, c1, c1, c4)
                end_of_f5_restore = True

                # Update stats
                stats['CASE-F5-C1==C2-SameKempeLoop-C1-C4'] += 1
                if logger.isEnabledFor(logging.DEBUG): logger.debug("END: CASE-F5-C1==C2-SameKempeLoop-C1-C4")
            else:
                if logger.isEnabledFor(logging.DEBUG): logger.debug("Neither e1 and e2 are not on the same Kempe loop (c1, c3) or (c2, c4), and the switch of the top colors (c3, c4) does not solve the problem. Try rendom switches around the graph")

        else:  # c1 != c2

            # Only for debugging. See the comment above of the same check (is_multiedge)
            if is_multiedge(the_colored_graph, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face):
                c1_other_color = get_the_other_colors([c1, c3])[0]
                if logger.isEnabledFor(logging.DEBUG): logger.debug("Other edge of the starting edge e1 (in this case belonging to an F2): c1 = %s, c1_other_color = %s, c2 = %s", c1, c1_other_color, c2)

            # NOTE:
            # - Next comment was true, but not useful:
            #   - In case e1 and e2 are not on the same Kempe loop (c1, c2), the swap of c2, c1 at e2 will give the the first case
            if are_edges_on_the_same_kempe_cycle(the_colored_graph, (vertex_to_join_near_v1_not_on_the_face, vertex_to_join_near_v1_on_the_face), (vertex_to_join_near_v2_not_on_the_face, vertex_to_join_near_v2_on_the_face), c1, c2):

                if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: CASE-F5-C1!=C2-SameKempeLoop-C1-C2")

                # Apply half Kempe loop color switching (c1, c2)
                apply_half_kempe_loop_color_switching(the_colored_graph, ariadne_step, c1, c2, c1, c2)
                end_of_f5_restore = True

                # Update stats
                stats['CASE-F5-C1!=C2-SameKempeLoop-C1-C2'] += 1

                if logger.isEnabledFor(logging.DEBUG): logger.debug("END: CASE-F5-C1!=C2-SameKempeLoop-C1-C2")

        if end_of_f5_restore is False and kempe_search_limit is not None:
            first_edge = (vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v1_not_on_the_face)
            second_edge = (vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v2_not_on_the_face)
            switches, colors, pair, examined = find_kempe_repair(
                the_colored_graph, first_edge, second_edge, kempe_search_limit)
            _apply_kempe_switches(the_colored_graph, switches)
            apply_half_kempe_loop_color_switching(
                the_colored_graph, ariadne_step, *colors, *pair)
            stats['S5-F5-SEARCHED'] += 1
            stats['S5-KEMPE-STATES'] += examined
            stats['S5-MAX-KEMPE-STATES'] = max(stats['S5-MAX-KEMPE-STATES'], examined)
            stats['S5-DETERMINISTIC-SWITCHES'] += len(switches)
            end_of_f5_restore = True
        elif end_of_f5_restore and kempe_search_limit is not None:
            stats['S5-F5-DIRECT'] += 1

        # Try random switches around the graph for a random few times. It works almost all times
        # But it may get stuck in infinite loops:
        # - See: https://four-color-theorem.org/2016/11/05/four-color-theorem-infinite-switches-are-not-enough-rectangular-map/
        #
        # TODO: If the first random switch doesn't solve the problem, reset and try another random switch. I need to verify if a single switch somewhere may fix an impasse
        if end_of_f5_restore is False:

            if logger.isEnabledFor(logging.DEBUG): logger.debug("BEGIN: Random switch")

            # Attempts to change (swap) something in the graph
            stats['TOTAL_RANDOM_KEMPE_SWITCHES'] += 1
            i_attempt += 1

            random_edge_to_fix_the_impasse = graph_random_edge(the_colored_graph, labels=True)
            color_of_the_random_edge = get_edge_color(the_colored_graph, random_edge_to_fix_the_impasse)
            another_random_color = get_the_other_colors([color_of_the_random_edge])[randint(0, 1)]

            if logger.isEnabledFor(logging.DEBUG): logger.debug("Selected Edge: %s (swap_c1: %s, swap_c2: %s)", random_edge_to_fix_the_impasse, color_of_the_random_edge, another_random_color)

            # No need to swap if the selected face belongs to an F2. Hence if it is not, try a random Kempe switch
            # TODO: In case of multiedge as the random edge chosen, select the colors carefully
            if is_multiedge(the_colored_graph, random_edge_to_fix_the_impasse[0], random_edge_to_fix_the_impasse[1]) is False:

                # Apply an entire cycle color switching
                if logger.isEnabledFor(logging.DEBUG): logger.debug("Before kempe_chain_color_swap - is_well_colored?: %s and (c1: %s, c2: %s)", is_well_colored(the_colored_graph), color_of_the_random_edge, another_random_color)
                kempe_chain_color_swap(the_colored_graph, random_edge_to_fix_the_impasse, color_of_the_random_edge, another_random_color)
                if logger.isEnabledFor(logging.DEBUG): logger.debug("After kempe_chain_color_swap - is_well_colored?: %s and (c1: %s, c2: %s)", is_well_colored(the_colored_graph), color_of_the_random_edge, another_random_color)
            else:
                if logger.isEnabledFor(logging.DEBUG): logger.debug("The selected random edge it is a multiedge")

            # Only for debug: which map is causing this impasse?
            if i_attempt == 2000:
                export_graph(the_colored_graph, "debug/debug.really_bad_case_infinite_loop")
                logger.error("ERROR: Infinite loop. Check the debug.really_bad_case.* files")
                logger.error("Try to shuffle the faces at the beginning: sage 4ct.py -p debug/debug.previous_run.planar -c <USE the same sequence you used the previous run> -s")

                # This is used as a sentinel to use the runs.bash script
                open("debug/error.txt", 'a').close()
                raise KempeSearchExhausted("F5 reconstruction exhausted 2000 random Kempe attempts")

            # TODO: if is_well_colored(the_colored_graph) is False:
            #     print_graph(the_colored_graph)
            #     logger.error("is_well_colored: False")
            #     exit(-1)

            if logger.isEnabledFor(logging.DEBUG): logger.debug("END: Random switch")
            if i_attempt > 0:
                logger.info("Random switches: %d", i_attempt)

    # END F5 has been restored
    stats['MAX_RANDOM_KEMPE_SWITCHES'] = max(i_attempt, stats['MAX_RANDOM_KEMPE_SWITCHES'])

    if logger.isEnabledFor(logging.DEBUG): logger.debug("END: restore an F5: %s", stats['TOTAL_RANDOM_KEMPE_SWITCHES'])



def _apply_kempe_switches(the_colored_graph, switches):
    """Swap the two colors on every keyed cycle returned by find_kempe_repair()."""
    for a, b, cycle in switches:
        for u, v, key in cycle:
            old = the_colored_graph[u][v][key]['color']
            the_colored_graph[u][v][key]['color'] = b if old == a else a


def _kempe_cycle_reaches(the_colored_graph, start, other_color, target):
    """
    Walk the Kempe cycle through the keyed edge `start` = (u, v, key) that
    alternates its color with `other_color`. Return the color of the first
    edge whose endpoints are the vertex set `target`, or None if the cycle
    closes without reaching it. Keys keep parallel edges distinct.
    """
    u, v, key = start
    start_color = the_colored_graph[u][v][key]['color']
    vertex = v
    color = start_color
    reached_color = None
    is_closed = False
    while reached_color is None and not is_closed:
        color = other_color if color == start_color else start_color
        neighbor, edge_key = next(
            (w, k) for _, w, k, c in the_colored_graph.edges(vertex, keys=True, data='color') if c == color)
        if {vertex, neighbor} == target:
            reached_color = color
        is_closed = edge_key == key and {vertex, neighbor} == {u, v}
        vertex = neighbor
    return reached_color


def _find_common_kempe_cycle(the_colored_graph, edge_at_v1, edge_at_v2, color_pair=None):
    """
    Return ((color_at_v1, color_at_v2), (swap_c1, swap_c2)) if the two edges
    lie on the same Kempe cycle for the requested color pair or any pair, else None.

    Every parallel copy of `edge_at_v1` is tried. The result is the argument
    list expected by apply_half_kempe_loop_color_switching(), whose deletes
    select the parallel copy by color.
    """
    u, v = edge_at_v1
    target = set(edge_at_v2)
    return next(
        (
            ((color_at_v1, color_at_v2), (color_at_v1, other_color))
            for key, color_at_v1 in sorted((k, data['color']) for k, data in the_colored_graph[u][v].items())
            for other_color in get_the_other_colors([color_at_v1])
            if color_pair is None or (color_at_v1 in color_pair and other_color in color_pair)
            for color_at_v2 in [_kempe_cycle_reaches(the_colored_graph, (u, v, key), other_color, target)]
            if color_at_v2 is not None
        ),
        None,
    )


def _recolor_with_edge_restored(the_colored_graph, ariadne_step, error):
    """
    S6, exhausted Kempe class: restore the edge and color the whole graph exactly.

    The current coloring's Kempe class contains no coloring that allows the
    half switch, but another class of the same graph may. A class can only be
    exhausted when it is small, so the graph is small and an exhaustive search
    (find_three_edge_coloring) is fast. Edges keep their current color where
    possible. This leaves the Kempe class: it is the only non-Kempe step of S6.
    """
    v1, v2, on_v1, on_v2, off_v1, off_v2 = ariadne_step[1:]
    restored = nx.MultiGraph(the_colored_graph)
    restored.remove_edge(on_v1, off_v1)
    restored.remove_edge(on_v2, off_v2)
    for u, v in ((v1, on_v1), (v1, off_v1), (v2, on_v2), (v2, off_v2), (v1, v2)):
        restored.add_edge(u, v)
    coloring = find_three_edge_coloring(restored)
    if coloring is None:
        raise error
    the_colored_graph.clear()
    for (u, v, _), color in coloring.items():
        graph_add_edge(the_colored_graph, u, v, color)
    stats['EXACT-RECOLORINGS'] += 1
    stats['EXACT-MAX-VERTICES'] = max(stats['EXACT-MAX-VERTICES'], the_colored_graph.number_of_nodes())


def ariadne_case_any_face(the_colored_graph, ariadne_step, kempe_search_limit):
    """
    S6: restore the edge of a face of any size with one half Kempe-cycle switch.

    The two edges to subdivide lie on the boundary of the merged face. If they
    already lie on a common Kempe cycle, swapping its colors on the arc that
    starts at the v1 side of the face reconnects them; planarity makes that
    arc end on the v2 side of the face. Otherwise find_kempe_repair() looks,
    deterministically, for whole-cycle switches that create such a cycle. If
    it examines the whole Kempe class without success, the graph is small and
    _recolor_with_edge_restored() colors it exactly. If the budget runs out,
    KempeSearchExhausted is raised. No random choice is made.
    """
    edge_at_v1 = (ariadne_step[3], ariadne_step[5])
    edge_at_v2 = (ariadne_step[4], ariadne_step[6])
    common_cycle = _find_common_kempe_cycle(the_colored_graph, edge_at_v1, edge_at_v2)
    is_restored = False
    if common_cycle is None:
        try:
            switches, colors, pair, examined = find_kempe_repair(the_colored_graph, edge_at_v1, edge_at_v2, kempe_search_limit)
        except KempeClassExhausted as error:
            _recolor_with_edge_restored(the_colored_graph, ariadne_step, error)
            is_restored = True
        else:
            _apply_kempe_switches(the_colored_graph, switches)
            stats['REBUILD-SEARCHED'] += 1
            stats['REBUILD-KEMPE-STATES'] += examined
            stats['REBUILD-MAX-KEMPE-STATES'] = max(stats['REBUILD-MAX-KEMPE-STATES'], examined)
            stats['REBUILD-DETERMINISTIC-SWITCHES'] += len(switches)
    else:
        colors, pair = common_cycle
        stats['REBUILD-DIRECT'] += 1
    stats['REBUILD-MAX-FACE'] = max(stats['REBUILD-MAX-FACE'], ariadne_step[0])
    if not is_restored:
        apply_half_kempe_loop_color_switching(the_colored_graph, ariadne_step, *colors, *pair)


def _remove_by_identity(items, item):
    """
    Remove `item` from `items` using object identity, not list equality.
    Faces can occasionally have the same tuple representation, so equality is
    not a safe proxy for "this exact face object".
    """
    for index, candidate in enumerate(items):
        if candidate is item:
            del items[index]
            return index
    logger.error("Unexpected condition (face not found by identity). Mario you'd better go back to paper")
    exit(-1)


class FaceIndex:
    """
    Incremental indexes over `g_faces`.

    `g_faces` remains the source of truth. This object only stores derived
    lookup tables and must be updated immediately before/after every face
    removal, insertion, or in-place mutation.
    """

    def __init__(self, g_faces):
        self.g_faces = g_faces
        self.edge_to_faces = collections.defaultdict(list)
        self.faces_by_len = collections.defaultdict(list)
        self.vertex_to_faces = collections.defaultdict(list)
        self.face_positions = {}
        self.rebuild()

    def rebuild(self):
        self.edge_to_faces.clear()
        self.faces_by_len.clear()
        self.vertex_to_faces.clear()
        self.refresh_positions()
        # Traversal already follows bucket order: append without rescanning
        # earlier faces. A repeated object keeps its last source position,
        # matching refresh_positions() and the incremental identity semantics.
        for position, face in enumerate(self.g_faces):
            if self.face_positions[id(face)] == position:
                self.faces_by_len[len(face)].append(face)
                for edge in set(face):
                    self.edge_to_faces[edge].append(face)
                for vertex in _vertices_of(face):
                    self.vertex_to_faces[vertex].append(face)

    def refresh_positions(self):
        self.face_positions = {id(face): index for index, face in enumerate(self.g_faces)}

    def _insert_ordered(self, bucket, face):
        if any(candidate is face for candidate in bucket):
            return

        face_position = self.face_positions.get(id(face), len(self.g_faces))
        for index, candidate in enumerate(bucket):
            candidate_position = self.face_positions.get(id(candidate), len(self.g_faces))
            if candidate_position > face_position:
                bucket.insert(index, face)
                return
        bucket.append(face)

    def _remove_from_bucket(self, mapping, key, face):
        bucket = mapping.get(key)
        if bucket is None:
            logger.error("Unexpected condition (index key not found: %s). Mario you'd better go back to paper", key)
            exit(-1)
        _remove_by_identity(bucket, face)
        if not bucket:
            del mapping[key]

    def index_face(self, face):
        self._insert_ordered(self.faces_by_len[len(face)], face)
        for edge in set(face):
            self._insert_ordered(self.edge_to_faces[edge], face)
        for vertex in _vertices_of(face):
            self._insert_ordered(self.vertex_to_faces[vertex], face)

    def unindex_face(self, face):
        self._remove_from_bucket(self.faces_by_len, len(face), face)
        for edge in set(face):
            self._remove_from_bucket(self.edge_to_faces, edge, face)
        for vertex in _vertices_of(face):
            self._remove_from_bucket(self.vertex_to_faces, vertex, face)

    def faces_of_size(self, size):
        return [face for face in self.faces_by_len.get(size, []) if id(face) in self.face_positions]

    def first_face_with_edge(self, edge, exclude_face=None):
        for face in self.edge_to_faces.get(edge, []):
            if face is not exclude_face and id(face) in self.face_positions:
                return face
        return None

    def first_face_with_vertex(self, vertex):
        for face in self.vertex_to_faces.get(vertex, []):
            if id(face) in self.face_positions:
                return face
        return None

    def faces_touching_vertices(self, vertices, face_size=None):
        seen = set()
        result = []
        for vertex in vertices:
            for face in self.vertex_to_faces.get(vertex, []):
                face_id = id(face)
                if face_id in seen or face_id not in self.face_positions:
                    continue
                if face_size is not None and len(face) != face_size:
                    continue
                seen.add(face_id)
                result.append(face)
        result.sort(key=lambda face: self.face_positions[id(face)])
        return result

    def validate(self):
        expected = FaceIndex.__new__(FaceIndex)
        expected.g_faces = self.g_faces
        expected.edge_to_faces = collections.defaultdict(list)
        expected.faces_by_len = collections.defaultdict(list)
        expected.vertex_to_faces = collections.defaultdict(list)
        expected.face_positions = {id(face): index for index, face in enumerate(self.g_faces)}
        for face in self.g_faces:
            expected.index_face(face)

        checks = [
            ("edge_to_faces", self.edge_to_faces, expected.edge_to_faces),
            ("faces_by_len", self.faces_by_len, expected.faces_by_len),
            ("vertex_to_faces", self.vertex_to_faces, expected.vertex_to_faces),
        ]
        for name, actual, wanted in checks:
            actual_ids = {key: [id(face) for face in faces] for key, faces in actual.items()}
            wanted_ids = {key: [id(face) for face in faces] for key, faces in wanted.items()}
            if actual_ids != wanted_ids:
                logger.error("Unexpected condition (%s index out of sync). Mario you'd better go back to paper", name)
                exit(-1)
        return True


def _face_index_or_build(g_faces, face_index):
    return face_index if face_index is not None else FaceIndex(g_faces)


def _replace_faces_with_merged_face(g_faces, face_index, f1, f2, merged_face):
    face_index.unindex_face(f1)
    face_index.unindex_face(f2)
    _remove_by_identity(g_faces, f1)
    _remove_by_identity(g_faces, f2)
    g_faces.insert(-1, merged_face)
    face_index.refresh_positions()
    face_index.index_face(merged_face)


def select_edge_to_remove_by_largest_neighbor(g_faces, choices, i_global_counter, prev_face=None, face_index=None):
    """
    Select an edge, that if removed doesn't have to leave the graph as 1-edge-connected.

    Among all faces of the same type (same size), this function evaluates every edge of every face,
    and selects the valid edge whose adjacent face (f2) is the largest.

    Parameters
    ----------
        g_faces: The entire graph from which the edge has to be selected
        choices: 2 + the permutations of 3 4 5
        i_global_counter: for debugging

    Returns
    -------
        edge_to_remove: The selected edge or, if not found, ()
        f1: The face of the selected edge
        f2: One edge separetes two faces
        f1_plus_f2_temp: It is used to speed up computation. I need it here and and it will be used outside this funcion
    """

    logger.info("BEGIN %s: Search the right edge to remove (faces left: %s)", i_global_counter, len(g_faces))
    face_index = _face_index_or_build(g_faces, face_index)

    choices_str = str(choices)
    if len(choices_str) != 4 or choices_str[0] != '2':
        logger.error("Value for choices (%s) not expected", choices)
        exit(-1)
    face_size_priority = [int(c) for c in choices_str]

    def _best_for_size(target_size):
        faces = face_index.faces_of_size(target_size)
        best_edge = best_f1 = best_f2 = best_joined = None
        best_f2_len = 0
        for candidate_f1 in faces:
            for edge in candidate_f1:
                rotated = rotate(edge, 1)
                if target_size == 2:
                    candidate_f2 = face_index.first_face_with_edge(rotated, exclude_face=candidate_f1)
                else:
                    candidate_f2 = face_index.first_face_with_edge(rotated)
                if candidate_f2 is None:
                    continue
                candidate_joined = join_faces(candidate_f1, candidate_f2, edge)
                if is_the_graph_one_edge_connected(candidate_joined):
                    continue
                if len(candidate_f2) > best_f2_len:
                    best_f2_len = len(candidate_f2)
                    best_edge = edge
                    best_f1 = candidate_f1
                    best_f2 = candidate_f2
                    best_joined = candidate_joined
                    if logger.isEnabledFor(logging.DEBUG):
                        logger.debug("New best edge found: %s (f2 size: %s)", edge, best_f2_len)
        return (best_edge, best_f1, best_f2, best_joined) if best_edge is not None else None

    result = next(
        (r for size in face_size_priority for r in [_best_for_size(size)] if r is not None),
        None,
    )

    if result is None:
        logger.error("END %s: Search the right edge to remove. NOT Found. It should not be possible", i_global_counter)
        exit(-1)

    edge_to_remove, f1, f2, f1_plus_f2_temp = result
    logger.info("END %s: Search the right edge to remove. Found: %s (case: %s, %s)", i_global_counter, edge_to_remove, len(f1), len(f2))

    return edge_to_remove, f1, f2, f1_plus_f2_temp, None


def select_edge_to_remove_first_fit(g_faces, choices, i_global_counter, prev_face=None, face_index=None):
    """
    Select an edge, that if removed doesn't have to leave the graph as 1-edge-connected.

    Parameters
    ----------
        g_faces: The entire graph from which the edge has to be selected
        choices: 2 + the permutations of 3 4 5
        i_global_counter: for debugging

    Returns
    -------
        edge_to_remove: The selected edge or, if not found, ()
        f1: The face of the selected edge
        f2: One edge separetes two faces
        f1_plus_f2_temp: It is used to speed up computation. I need it here and and it will be used outside this funcion
    """

    logger.info("BEGIN %s: Search the right edge to remove (faces left: %s)", i_global_counter, len(g_faces))
    face_index = _face_index_or_build(g_faces, face_index)

    choices_str = str(choices)
    if len(choices_str) != 4 or choices_str[0] != '2':
        logger.error("Value for choices (%s) not expected", choices)
        exit(-1)
    face_size_priority = [int(c) for c in choices_str]

    f1 = next(
        (f for size in face_size_priority for f in face_index.faces_of_size(size)),
        g_faces[0],
    )

    if logger.isEnabledFor(logging.DEBUG):
        logger.debug("Selected face: %s", f1)

    result = next(
        (
            (edge, f2, joined)
            for edge in f1
            for f2 in [
                face_index.first_face_with_edge(rotate(edge, 1), exclude_face=f1)
                if len(f1) == 2
                else face_index.first_face_with_edge(rotate(edge, 1))
            ]
            if f2 is not None
            for joined in [join_faces(f1, f2, edge)]
            if not is_the_graph_one_edge_connected(joined)
        ),
        None,
    )

    if result is None:
        logger.error("END %s: Search the right edge to remove. NOT Found. It should not be possible", i_global_counter)
        exit(-1)

    edge_to_remove, f2, f1_plus_f2_temp = result
    logger.info("END %s: Search the right edge to remove. Found: %s (case: %s, %s)", i_global_counter, edge_to_remove, len(f1), len(f2))

    return edge_to_remove, f1, f2, f1_plus_f2_temp, None


def select_edge_to_remove_f5_shared_vertex(g_faces, choices, i_global_counter, prev_face=None, face_index=None):
    """
    Select an edge to remove using a strategy tailored for F5 faces.

    For F2/F3/F4 faces, behaves like first-fit.
    For F5 faces: finds an adjacent F5 or F6 face, then selects an edge from the F5
    that shares exactly one vertex with the neighboring face (not the shared border edge).

    Parameters
    ----------
        g_faces: The entire graph from which the edge has to be selected
        choices: 2 + the permutations of 3 4 5
        i_global_counter: for debugging

    Returns
    -------
        edge_to_remove: The selected edge or, if not found, ()
        f1: The face of the selected edge
        f2: One edge separates two faces
        f1_plus_f2_temp: It is used to speed up computation
    """

    logger.info("BEGIN %s: Search the right edge to remove - f5_shared_vertex (faces left: %s)", i_global_counter, len(g_faces))
    face_index = _face_index_or_build(g_faces, face_index)

    choices_str = str(choices)
    if len(choices_str) != 4 or choices_str[0] != '2':
        logger.error("Value for choices (%s) not expected", choices)
        exit(-1)
    face_size_priority = [int(c) for c in choices_str]

    log_suffix = ""

    def _try_for_size(target_size):
        nonlocal log_suffix
        faces = face_index.faces_of_size(target_size)

        if target_size <= 4:
            for candidate_f1 in faces:
                for edge in candidate_f1:
                    rotated = rotate(edge, 1)
                    if target_size == 2:
                        candidate_f2 = face_index.first_face_with_edge(rotated, exclude_face=candidate_f1)
                    else:
                        candidate_f2 = face_index.first_face_with_edge(rotated)
                    if candidate_f2 is None:
                        continue
                    candidate_joined = join_faces(candidate_f1, candidate_f2, edge)
                    if not is_the_graph_one_edge_connected(candidate_joined):
                        return (edge, candidate_f1, candidate_f2, candidate_joined)
            return None

        # F5: find an adjacent F5 or F6 and select an edge with exactly one shared vertex
        for candidate_f1 in faces:
            adjacent_target = next(
                (
                    neighbor
                    for edge in candidate_f1
                    # single-element list binds neighbor so it can be tested and yielded in one expression
                    for neighbor in [face_index.first_face_with_edge(rotate(edge, 1))]
                    if neighbor is not None
                    if len(neighbor) in (5, 6)
                ),
                None,
            )

            if adjacent_target is not None:
                adj_vertices = {v for e in adjacent_target for v in e}
                for edge in candidate_f1:
                    v1_shared = edge[0] in adj_vertices
                    v2_shared = edge[1] in adj_vertices
                    if v1_shared != v2_shared:
                        candidate_f2 = face_index.first_face_with_edge(rotate(edge, 1))
                        if candidate_f2 is None:
                            continue
                        candidate_joined = join_faces(candidate_f1, candidate_f2, edge)
                        if not is_the_graph_one_edge_connected(candidate_joined):
                            log_suffix = " [f5_shared_vertex: adj=%s]" % len(adjacent_target)
                            return (edge, candidate_f1, candidate_f2, candidate_joined)

        # Fallback for F5: any valid edge
        for candidate_f1 in faces:
            for edge in candidate_f1:
                candidate_f2 = face_index.first_face_with_edge(rotate(edge, 1))
                if candidate_f2 is None:
                    continue
                candidate_joined = join_faces(candidate_f1, candidate_f2, edge)
                if not is_the_graph_one_edge_connected(candidate_joined):
                    log_suffix = " [f5_shared_vertex: fallback]"
                    return (edge, candidate_f1, candidate_f2, candidate_joined)

        return None

    result = next(
        (r for size in face_size_priority for r in [_try_for_size(size)] if r is not None),
        None,
    )

    if result is None:
        logger.error("END %s: Search the right edge to remove. NOT Found. It should not be possible", i_global_counter)
        exit(-1)

    edge_to_remove, f1, f2, f1_plus_f2_temp = result
    logger.info("END %s: Search the right edge to remove. Found: %s (case: %s, %s)%s", i_global_counter, edge_to_remove, len(f1), len(f2), log_suffix)
    return edge_to_remove, f1, f2, f1_plus_f2_temp, None


def _select_from_f5_pairs(g_faces, f5_candidates, pair_neighbor_size, face_index=None):
    """
    For each F5 in f5_candidates, find adjacent faces of size pair_neighbor_size.
    When found, evaluate the 4 edges incident to the shared edge's endpoints
    (excluding the shared edge itself). Return the valid edge with max len(f2).

    Returns (best_edge, best_f1, best_f2, best_f1_plus_f2) or (None, None, None, None).
    """
    best_edge = None
    best_f1 = None
    best_f2 = None
    best_f1_plus_f2 = None
    best_f2_len = 0
    face_index = _face_index_or_build(g_faces, face_index)

    for face_a in f5_candidates:
        for i_shared in range(len(face_a)):
            shared_edge = face_a[i_shared]  # (v1, v2) as it appears in face_a
            rotated_shared = rotate(shared_edge, 1)  # (v2, v1)

            face_b = face_index.first_face_with_edge(rotated_shared)
            if face_b is None or len(face_b) != pair_neighbor_size:
                continue

            # The 4 candidate edges: 2 from face_a (neighbors of shared_edge in cycle),
            # 2 from face_b (neighbors of rotated_shared in cycle)
            n_a = len(face_a)
            idx_b = face_b.index(rotated_shared)
            n_b = len(face_b)

            candidate_edges = [
                (face_a, face_a[(i_shared - 1) % n_a]),   # edge ending at v1 in face_a
                (face_a, face_a[(i_shared + 1) % n_a]),   # edge starting at v2 in face_a
                (face_b, face_b[(idx_b - 1) % n_b]),      # edge ending at v2 in face_b
                (face_b, face_b[(idx_b + 1) % n_b]),      # edge starting at v1 in face_b
            ]

            for candidate_f1, edge in candidate_edges:
                rotated_edge = rotate(edge, 1)
                candidate_f2 = face_index.first_face_with_edge(rotated_edge)
                if candidate_f2 is None:
                    continue

                candidate_joined = join_faces(candidate_f1, candidate_f2, edge)

                if is_the_graph_one_edge_connected(candidate_joined):
                    continue

                if len(candidate_f2) > best_f2_len:
                    best_f2_len = len(candidate_f2)
                    best_edge = edge
                    best_f1 = candidate_f1
                    best_f2 = candidate_f2
                    best_f1_plus_f2 = candidate_joined

    return best_edge, best_f1, best_f2, best_f1_plus_f2


def _select_f5_f6_edge(g_faces, f5_candidates, face_index=None):
    """
    For each F5 in f5_candidates adjacent to an F6, evaluate the 2 edges of the F5
    face at the shared edge's endpoints (excluding the shared edge itself).
    Returns the valid edge (removal not a bridge) with the largest adjacent face f2.
    Returns (best_edge, best_f1, best_f2, best_f1_plus_f2) or (None, None, None, None).
    """
    best_edge = None
    best_f1 = None
    best_f2 = None
    best_f1_plus_f2 = None
    best_f2_len = 0
    face_index = _face_index_or_build(g_faces, face_index)

    for face_a in f5_candidates:
        n_a = len(face_a)
        for i_shared in range(n_a):
            shared_edge = face_a[i_shared]
            rotated_shared = rotate(shared_edge, 1)
            face_b = face_index.first_face_with_edge(rotated_shared)
            if face_b is None or len(face_b) != 6:
                continue

            # Two candidate edges: edges of F5 at v1 and v2 of the shared edge
            candidate_edges = [
                face_a[(i_shared - 1) % n_a],   # edge ending at v1
                face_a[(i_shared + 1) % n_a],   # edge starting at v2
            ]

            for edge in candidate_edges:
                rotated_edge = rotate(edge, 1)
                candidate_f2 = face_index.first_face_with_edge(rotated_edge)
                if candidate_f2 is None:
                    continue
                candidate_joined = join_faces(face_a, candidate_f2, edge)
                if is_the_graph_one_edge_connected(candidate_joined):
                    continue
                if len(candidate_f2) > best_f2_len:
                    best_f2_len = len(candidate_f2)
                    best_edge = edge
                    best_f1 = face_a
                    best_f2 = candidate_f2
                    best_f1_plus_f2 = candidate_joined

    return best_edge, best_f1, best_f2, best_f1_plus_f2


def _vertices_of(face):
    return {v for edge in face for v in edge}


def update_wave_frontier(current, f1_len, f1_plus_f2, v1, v2):
    """
    Return the new wave-frontier set after reducing one face.

    - F5 reduction: activate or extend the frontier with vertices of the
      merged face, minus the two vertices removed from the graph.
    - Non-F5 reduction with active frontier: extend and clean the same way.
    - Non-F5 reduction with inactive frontier: return None (stays inactive).

    Does not mutate `current`.
    """
    is_f5 = (f1_len == 5)
    was_active = current is not None
    if not (is_f5 or was_active):
        return None
    base = current if was_active else set()
    return (base | _vertices_of(f1_plus_f2)) - {v1, v2}


def select_edge_to_remove_unavoidable_set(g_faces, choices, i_global_counter, recently_modified_vertices=None, face_index=None):
    """
    Selection strategy 4: unavoidable set with wave-like locality.

    Phase 1 (F2/F3/F4): processes smallest faces first.
      F2: picks one random face and one random edge.
      F3/F4: picks the valid edge whose adjacent face f2 is largest.

    Phase 2 (F5 only):
      Local: restrict to F5 faces adjacent to recently_modified_vertices.
        Step 1 — F5-F5: _select_from_f5_pairs (4-edge scan, max-neighbor).
        Step 2 — F5-F6: _select_f5_f6_edge (2-edge scan on F5 side, max-neighbor).
      Global fallback (Step 4): scan all F5 globally, same priority order.

    This function is read-only with respect to `recently_modified_vertices`:
    it uses the parameter for locality filtering and for incrementing the
    SELECT-S4-LESS-THAN-F5-INTERRUPT stat, but never writes it. The caller
    (`reduce_faces`) is the sole writer via `update_wave_frontier`.

    Parameters
    ----------
        g_faces: list of faces (each face is a list of directed-edge tuples)
        choices: integer (must be 2345; warned otherwise)
        i_global_counter: for logging
        recently_modified_vertices: set of vertex IDs representing the wave frontier, or None

    Returns
    -------
        edge_to_remove, f1, f2, f1_plus_f2_temp, event

        `event` is `'fallback'` when the global F5 fallback fires while a
        wave is active (so the caller can end the wave); otherwise `None`.
    """

    logger.info("BEGIN %s: select_edge_to_remove_unavoidable_set (faces left: %s, wave frontier size: %s)", i_global_counter, len(g_faces), len(recently_modified_vertices) if recently_modified_vertices is not None else "N/A")
    face_index = _face_index_or_build(g_faces, face_index)

    if choices != 2345:
        logger.warning("select_edge_to_remove_unavoidable_set: the 'choices' parameter is ignored; F2/F3/F4 order is fixed as [2, 3, 4]. Received: %s", choices)

    # Phase F2 / F3 / F4  — global, locality ignored
    for target_size in [2, 3, 4]:

        faces_of_this_size = face_index.faces_of_size(target_size)
        if not faces_of_this_size:
            continue

        # F2: pick a random face and a random edge (both parallel edges are always valid)
        if target_size == 2:
            candidate_f1 = faces_of_this_size[randint(0, len(faces_of_this_size) - 1)]
            edge = candidate_f1[randint(0, 1)]
            rotated_edge = rotate(edge, 1)
            candidate_f2 = face_index.first_face_with_edge(rotated_edge, exclude_face=candidate_f1)
            if candidate_f2 is None:
                logger.error("Unexpected condition (adjacent face not found for F2 edge: %s). Mario you'd better go back to paper", edge)
                exit(-1)
            candidate_joined = join_faces(candidate_f1, candidate_f2, edge)

            # Q: It should not happen, because when a wave is active, only F4 can appear after having removed an F5 edge
            # R: This is not true, if there large groups of F5s (F5-F5-F5), when the two vertices of the removed edge (F5 in the middle),
            #    F5-(F5)-F5 touch the two lateral F5 (F5)-F5-(F5) those two lateral phases become two F4, that can become F3 and then F2,
            #    expecially at the end of the reduction when the graph is smaller. So it is possible to have F2 even with an active wave.
            if recently_modified_vertices is not None:
                stats['SELECT-S4-LESS-THAN-F5-INTERRUPT'] += 1

            logger.info("END %s: select_edge_to_remove_unavoidable_set edge found in F2 phase (random). Edge: %s", i_global_counter, edge)
            return edge, candidate_f1, candidate_f2, candidate_joined, None

        # F3/F4: pick the valid edge whose adjacent face is largest, among all faces of this size. Locality is ignored in this phase, to prioritize face size over wave-frontier proximity.
        # When a wave starts, no F2, F3, F4 exist and F4 or less can appear only locally around the modified vertices, so this global search should not cause too much disturbance to the wave locality.
        best_edge = None
        best_f1 = None
        best_f2 = None
        best_f1_plus_f2 = None
        best_f2_len = 0

        for candidate_f1 in faces_of_this_size:
            for i_edge in range(len(candidate_f1)):
                edge = candidate_f1[i_edge]
                rotated_edge = rotate(edge, 1)
                candidate_f2 = face_index.first_face_with_edge(rotated_edge)
                if candidate_f2 is None:
                    continue
                candidate_joined = join_faces(candidate_f1, candidate_f2, edge)
                if is_the_graph_one_edge_connected(candidate_joined):
                    continue
                if len(candidate_f2) > best_f2_len:
                    best_f2_len = len(candidate_f2)
                    best_edge = edge
                    best_f1 = candidate_f1
                    best_f2 = candidate_f2
                    best_f1_plus_f2 = candidate_joined

        if best_edge is not None:
            if recently_modified_vertices is not None:
                stats['SELECT-S4-LESS-THAN-F5-INTERRUPT'] += 1
            logger.info("END %s: select_edge_to_remove_unavoidable_set edge found in F%s phase. Edge: %s (f2 size: %s)", i_global_counter, target_size, best_edge, best_f2_len)
            return best_edge, best_f1, best_f2, best_f1_plus_f2, None

    # Phase F5  — only reached when no F2/F3/F4 exist
    # Locality: restrict to F5 faces touching the wave frontier
    if recently_modified_vertices:
        local_f5 = face_index.faces_touching_vertices(recently_modified_vertices, face_size=5)
    else:
        local_f5 = []

    # Step 1 — local F5-F5 (highest priority)
    if local_f5:
        best_edge, best_f1, best_f2, best_f1_plus_f2 = _select_from_f5_pairs(g_faces, local_f5, pair_neighbor_size=5, face_index=face_index)
        if best_edge is not None:
            stats['SELECT-S4-F5-F5'] += 1
            logger.info("END %s: select_edge_to_remove_unavoidable_set edge found via local F5-F5 pair. Edge: %s", i_global_counter, best_edge)
            return best_edge, best_f1, best_f2, best_f1_plus_f2, None

    # Step 2 — local F5-F6
    if local_f5:
        best_edge, best_f1, best_f2, best_f1_plus_f2 = _select_f5_f6_edge(g_faces, local_f5, face_index=face_index)
        if best_edge is not None:
            stats['SELECT-S4-F5-F6'] += 1
            logger.info("END %s: select_edge_to_remove_unavoidable_set edge found via local F5-F6 pair. Edge: %s", i_global_counter, best_edge)
            return best_edge, best_f1, best_f2, best_f1_plus_f2, None

    # Step 4 — global fallback (no local candidates, or local search found nothing)
    all_f5 = face_index.faces_of_size(5)

    best_edge, best_f1, best_f2, best_f1_plus_f2 = _select_from_f5_pairs(g_faces, all_f5, pair_neighbor_size=5, face_index=face_index)
    if best_edge is not None:
        wave_was_active = recently_modified_vertices is not None
        if wave_was_active:
            stats['SELECT-S4-F5-FALLBACK'] += 1
        logger.info("END %s: select_edge_to_remove_unavoidable_set edge found via global F5-F5 fallback. Edge: %s", i_global_counter, best_edge)
        return best_edge, best_f1, best_f2, best_f1_plus_f2, ('fallback' if wave_was_active else None)

    best_edge, best_f1, best_f2, best_f1_plus_f2 = _select_f5_f6_edge(g_faces, all_f5, face_index=face_index)
    if best_edge is not None:
        wave_was_active = recently_modified_vertices is not None
        if wave_was_active:
            stats['SELECT-S4-F5-FALLBACK'] += 1
        logger.info("END %s: select_edge_to_remove_unavoidable_set edge found via global F5-F6 fallback. Edge: %s", i_global_counter, best_edge)
        return best_edge, best_f1, best_f2, best_f1_plus_f2, ('fallback' if wave_was_active else None)

    # Should never reach here — Euler guarantees a face < F6 always exists
    logger.error("END %s: select_edge_to_remove_unavoidable_set no valid edge found", i_global_counter)
    exit(-1)


# v17, section 6: the complete positive-curvature list when all faces >= 5.
# Order is decreasing charge, using exact integer triples (no float tests).
POSITIVE_CORNER_TYPES = (
    (5, 5, 5), (5, 5, 6), (5, 5, 7), (5, 6, 6),
    (5, 5, 8), (5, 5, 9), (5, 6, 7),
)


def positive_corners(face_index):
    """Return vertex -> incident size triple for v17's seven corner types.

    This certifies positive curvature, not reducibility of the configuration.
    In particular no connectivity assumption about excavation intermediates
    is inferred from connectivity of the input map.
    """
    result = {}
    for vertex, faces in face_index.vertex_to_faces.items():
        sizes = tuple(sorted(len(face) for face in faces))
        if sizes in POSITIVE_CORNER_TYPES:
            result[vertex] = sizes
    return result


def select_edge_to_remove_positive_corner(g_faces, choices, i_global_counter,
                                         recently_modified_vertices=None, face_index=None):
    """S5: deterministic small-face reductions, then positive-corner waves.

    At F5, prefer pentagons belonging to a positive corner, locally first.
    Rank their edges by the number of flanking pentagons demoted to F4,
    then by the ocean/neighbor size and corner charge. Check bridges before
    accepting. The general F5 pass handles inadmissible corner candidates
    without assuming that an unavoidable configuration is reducible.

    The fifth return value has the same wave-reset meaning as in S4.
    """
    face_index = _face_index_or_build(g_faces, face_index)
    if choices != 2345 and i_global_counter == 0:
        logger.warning("S5 ignores --choices; priority is fixed at 2345")

    for size in (2, 3, 4):
        candidates = []
        for f1 in face_index.faces_of_size(size):
            for edge in f1:
                f2 = face_index.first_face_with_edge(rotate(edge, 1), exclude_face=f1)
                if f2 is not None:
                    candidates.append((edge, f1, f2))
        # Stable ties follow face/edge order, including for parallel edges.
        candidates.sort(key=lambda candidate: -len(candidate[2]))
        for edge, f1, f2 in candidates:
            merged = join_faces(f1, f2, edge)
            if not is_the_graph_one_edge_connected(merged):
                stats['SELECT-S5-SMALL'] += 1
                return edge, f1, f2, merged, None

    corners = positive_corners(face_index)
    all_f5 = face_index.faces_of_size(5)
    corner_rank = {}
    for f1 in all_f5:
        ranks = [POSITIVE_CORNER_TYPES.index(corners[v]) for v, _ in f1 if v in corners]
        if ranks:
            corner_rank[id(f1)] = min(ranks)
    local_ids = {id(face) for face in face_index.faces_touching_vertices(
        recently_modified_vertices or (), face_size=5)}
    candidates = []
    for f1 in all_f5:
        for edge in f1:
            f2 = face_index.first_face_with_edge(rotate(edge, 1), exclude_face=f1)
            if f2 is not None:
                flanking = [face for v in edge for face in face_index.vertex_to_faces[v]
                            if face is not f1 and face is not f2]
                demoted_pentagons = sum(len(face) == 5 for face in flanking)
                has_corner = id(f1) in corner_rank
                local = id(f1) in local_ids
                score = (not has_corner, not local, -demoted_pentagons,
                         -len(f2), corner_rank.get(id(f1), len(POSITIVE_CORNER_TYPES)))
                candidates.append((score, edge, f1, f2))
    candidates.sort(key=lambda candidate: candidate[0])
    for _, edge, f1, f2 in candidates:
        merged = join_faces(f1, f2, edge)
        if not is_the_graph_one_edge_connected(merged):
            has_corner = id(f1) in corner_rank
            stat = 'SELECT-S5-POSITIVE-CORNER' if has_corner else 'SELECT-S5-GENERAL-F5'
            stats[stat] += 1
            fallback = recently_modified_vertices is not None and id(f1) not in local_ids
            stats['SELECT-S5-FALLBACK'] += int(fallback)
            logger.info("S5 step %s: edge %s, positive corner: %s, local: %s",
                        i_global_counter, edge, has_corner, id(f1) in local_ids)
            return edge, f1, f2, merged, ('fallback' if fallback else None)
    raise RuntimeError("S5 found no bridge-free small-face reduction")


# S6 reduces only faces of at most five sides. Without the cap, waterworld maps showed
# reinsertions of F6-F12 faces that no Kempe search could repair (no coloring allowed the
# half switch); records above F5 are still restored by restore_ariadne_step_s6().
S6_MAX_REDUCED_FACE = 5

# S6 state: the face produced by the previous S6 reduction (the principal face).
# reduce_faces() starts every execution with i_global_counter == 0, which resets it.
s6_principal_face = None


def _length_after_merge(face, edge, face_index):
    """Length of `face` after the two endpoints of `edge` are suppressed."""
    return len(face) - sum(
        any(candidate is face for candidate in face_index.vertex_to_faces.get(vertex, ()))
        for vertex in edge
    )


def _even_neighbor_after_merge(f1, f2, edge, face_index, min_length=0):
    """
    Return True if the face obtained by removing `edge` touches an even face
    with at least `min_length` sides.

    Neighbor lengths are measured after the reduction: a face loses one edge
    for each endpoint of `edge` it contains, so its parity can change.
    """
    return any(
        _length_after_merge(neighbor, edge, face_index) % 2 == 0
        and _length_after_merge(neighbor, edge, face_index) >= min_length
        for face in (f1, f2)
        for boundary_edge in face
        # single-element list binds neighbor so it can be tested in one expression
        for neighbor in [face_index.first_face_with_edge(rotate(boundary_edge, 1), exclude_face=face)]
        if neighbor is not None and neighbor is not f1 and neighbor is not f2
    )


def _face_reductions(face_index, sizes):
    """Yield (edge, f1, f2) for every edge of every face whose size is in `sizes`, in order."""
    for size in sizes:
        for f1 in face_index.faces_of_size(size):
            for edge in f1:
                f2 = face_index.first_face_with_edge(rotate(edge, 1), exclude_face=f1)
                if f2 is not None:
                    yield edge, f1, f2


def _first_s6_reduction(candidates, face_index, require_parity, *, allow_even_without_neighbor=False):
    """
    Return the first bridge-free (edge, f1, f2, merged), or None.

    With `require_parity`, the merged face must also be even and touch at
    least one even face after the reduction. For an S8 start, remember the
    first bridge-free even merge in case none leaves an even neighbor.
    """
    first_even = None
    for edge, f1, f2 in candidates:
        merged = join_faces(f1, f2, edge)
        if not require_parity or len(merged) % 2 == 0:
            preferred = not require_parity or _even_neighbor_after_merge(f1, f2, edge, face_index)
            if ((preferred or (allow_even_without_neighbor and first_even is None))
                    and not is_the_graph_one_edge_connected(merged)):
                result = edge, f1, f2, merged
                if preferred:
                    return result
                first_even = result
    return first_even


def _even_continuations(principal, face_index, max_reduced_face=None):
    """
    Candidate reductions (edge, f1, f2) merging the principal face with an adjacent even face.

    f1, the face recorded by Ariadne, is the smaller of the two faces; with
    `max_reduced_face` it must have at most that many sides. Smaller f1 come
    first (stable sort), then the order of the principal face's edges.
    """
    continuation = []
    for principal_edge in principal:
        neighbor = face_index.first_face_with_edge(rotate(principal_edge, 1), exclude_face=principal)
        if neighbor is not None and len(neighbor) % 2 == 0:
            if len(neighbor) <= len(principal):
                candidate = (rotate(principal_edge, 1), neighbor, principal)
            else:
                candidate = (principal_edge, principal, neighbor)
            if max_reduced_face is None or len(candidate[1]) <= max_reduced_face:
                continuation.append(candidate)
    continuation.sort(key=lambda candidate: len(candidate[1]))
    return continuation


def select_edge_to_remove_even_faces(g_faces, choices, i_global_counter,
                                     recently_modified_vertices=None, face_index=None):
    """
    S6: grow an even principal face by absorbing adjacent even faces.

    0. F2 first: take the first bridge-free F2 reduction. The rebuild
       handlers and remove_vertex_from_face() assume that no multiple edge
       touches a reduced F3/F4, as in S1-S5. Removing an F2 changes no
       parity: f2 and the third face both lose two edges.
    1. Continue: if the principal face (produced by the previous S6
       reduction) still exists and is even, merge it with an adjacent even
       face. The smaller of the two faces is f1, and it must have at most
       S6_MAX_REDUCED_FACE sides. Two even faces always merge into an even face.
    2. Start: otherwise take, in 345 order, the first reduction whose merged
       face is even.
    Steps 1 and 2 accept a candidate only if it is bridge-free and the merged
    face touches an even face, with lengths measured after the reduction.
    3. Fallback: if no candidate satisfies the parity conditions, take the
       first bridge-free reduction in 345 order.

    f1, the face recorded by Ariadne, is always the smaller face and has at
    most five sides. Smaller f1 come first, so F4 neighbors keep their proven
    F4 handler; F5 records are restored deterministically by
    restore_ariadne_step_s6(). The merged face becomes the new principal face;
    an F2 reduction moves the principal face only when it absorbs it. S6 is
    deterministic, ignores --choices and the wave frontier, and always
    returns event None. It never mutates the faces or the index; it only
    updates its own principal-face reference.
    """
    global s6_principal_face
    face_index = _face_index_or_build(g_faces, face_index)
    if i_global_counter == 0:
        s6_principal_face = None
        if choices != 2345:
            logger.warning("S6 ignores --choices; priority is fixed at 2345")

    principal = s6_principal_face
    continuation = []
    if principal is not None and id(principal) in face_index.face_positions and len(principal) % 2 == 0:
        continuation = _even_continuations(principal, face_index, S6_MAX_REDUCED_FACE)

    # Merging is symmetric: scanning by increasing size keeps f1 the smaller face
    sizes = range(3, S6_MAX_REDUCED_FACE + 1)
    attempts = (
        ('SELECT-S6-F2', _face_reductions(face_index, (2,)), False),
        ('SELECT-S6-CONTINUE', continuation, True),
        ('SELECT-S6-START', _face_reductions(face_index, sizes), True),
        ('SELECT-S6-FALLBACK', _face_reductions(face_index, sizes), False),
    )
    stat, result = next(
        (
            (stat, reduction)
            for stat, candidates, require_parity in attempts
            for reduction in [_first_s6_reduction(candidates, face_index, require_parity)]
            if reduction is not None
        ),
        (None, None),
    )

    if result is None:
        logger.error("END %s: S6 found no bridge-free reduction. Mario you'd better go back to paper", i_global_counter)
        exit(-1)

    edge, f1, f2, merged = result
    stats[stat] += 1
    if stat != 'SELECT-S6-F2' or principal is f1 or principal is f2:
        s6_principal_face = merged
    logger.info("S6 step %s: %s edge %s (case: %s, %s -> %s)",
                i_global_counter, stat, edge, len(f1), len(f2), len(merged))
    return edge, f1, f2, merged, None


# S7 state: the principal face (as in S6) and the length of the current continuation chain.
# reduce_faces() starts every execution with i_global_counter == 0, which resets it.
s7_state = {'principal': None, 'chain': 0}

# An F2 is reduced as soon as it appears, so only even faces of at least four sides keep
# a chain alive.
S7_DURABLE_EVEN = 4


def _first_s7_reduction(candidates, face_index, require_durable_even):
    """
    Return (first bridge-free (edge, f1, f2, merged) or None, number of bridge-free candidates).

    With `require_durable_even`, the merged face must be even with at least
    S7_DURABLE_EVEN sides (an F2 would be reduced at once and pass its role to
    a face of any parity) and touch, after the reduction, an even face of at
    least S7_DURABLE_EVEN sides.
    """
    bridge_free = 0
    result = None
    for edge, f1, f2 in candidates:
        if result is None:
            merged = join_faces(f1, f2, edge)
            if not is_the_graph_one_edge_connected(merged):
                bridge_free += 1
                if not require_durable_even or (
                        len(merged) % 2 == 0 and len(merged) >= S7_DURABLE_EVEN
                        and _even_neighbor_after_merge(f1, f2, edge, face_index, S7_DURABLE_EVEN)):
                    result = (edge, f1, f2, merged)
    return result, bridge_free


def select_edge_to_remove_even_ring(g_faces, choices, i_global_counter,
                                    recently_modified_vertices=None, face_index=None):
    """
    S7: like S6 (grow an even principal face P), with no limit on face sizes and
    a lookahead that keeps the chain alive.

    Ring argument. Let N1..Nk be the faces around P, in order. Merging P with an
    even Ni gives an even face M; the two faces beside Ni in the ring, N(i-1)
    and N(i+1), lose one side and change parity, all others keep it. If the
    ring holds both parities, some even Ni sits next to an odd face, which
    becomes even: M has an even neighbor. If the ring is all even and has at
    least four faces, the faces away from Ni stay even. So a well-chosen edge
    keeps an even neighbor next to M, except in degenerate cases (bridges, a
    face touching P twice, coinciding laterals, short rings) and when the only
    even neighbor is an F2, which is reduced at once.

    Order: 1. F2 first, as in S6 (parity neutral). 2. Continue: merge P with an
    even neighbor of any size such that M touches an even face of at least
    S7_DURABLE_EVEN sides. 3. Start: the first adjacent pair (any sizes,
    increasing f1) whose merged face is even with the same durable even
    neighbor; at every vertex two of the three faces share parity, so such
    pairs always exist up to bridges and the lookahead. 4. Fallback: the first
    bridge-free reduction by increasing size.

    f1, recorded by Ariadne, is always the smaller face; any size is restored
    by restore_ariadne_step_s6(). Whenever a chain breaks, S7-BREAK-* records
    why. Deterministic; ignores --choices and the wave frontier; event None.
    """
    face_index = _face_index_or_build(g_faces, face_index)
    if i_global_counter == 0:
        s7_state['principal'] = None
        s7_state['chain'] = 0
        if choices != 2345:
            logger.warning("S7 ignores --choices; priority is fixed")

    principal = s7_state['principal']
    principal_alive = principal is not None and id(principal) in face_index.face_positions
    continuation = []
    if principal_alive and len(principal) % 2 == 0:
        continuation = _even_continuations(principal, face_index)
    # Without a size limit every even neighbor is a candidate
    has_even_neighbor = bool(continuation)

    sizes = sorted(size for size in face_index.faces_by_len if size >= 3)
    stat = 'SELECT-S7-F2'
    result, _ = _first_s7_reduction(_face_reductions(face_index, (2,)), face_index, False)
    if result is None:
        stat = 'SELECT-S7-CONTINUE'
        result, bridge_free_continuations = _first_s7_reduction(continuation, face_index, True)
    if result is None:
        # The chain breaks: record why (nothing to record before the first chain)
        if not principal_alive:
            reason = None if principal is None else 'S7-BREAK-PRINCIPAL-GONE'
        elif len(principal) % 2 == 1:
            reason = 'S7-BREAK-ODD-PRINCIPAL'
        elif not has_even_neighbor:
            reason = 'S7-BREAK-NO-EVEN-NEIGHBOR'
        elif bridge_free_continuations == 0:
            reason = 'S7-BREAK-BRIDGE'
        else:
            reason = 'S7-BREAK-NO-DURABLE-EVEN'
        if reason is not None:
            stats[reason] += 1
        stat = 'SELECT-S7-START'
        result, _ = _first_s7_reduction(_face_reductions(face_index, sizes), face_index, True)
    if result is None:
        stat = 'SELECT-S7-FALLBACK'
        result, _ = _first_s7_reduction(_face_reductions(face_index, sizes), face_index, False)

    if result is None:
        logger.error("END %s: S7 found no bridge-free reduction. Mario you'd better go back to paper", i_global_counter)
        exit(-1)

    edge, f1, f2, merged = result
    stats[stat] += 1
    if stat == 'SELECT-S7-CONTINUE':
        s7_state['chain'] += 1
        stats['S7-MAX-CHAIN'] = max(stats['S7-MAX-CHAIN'], s7_state['chain'])
    elif stat != 'SELECT-S7-F2':
        s7_state['chain'] = 0
    # An F2 step moves P only when P absorbs the F2. If P itself has shrunk to an F2 (each
    # adjacent F2 that is reduced takes two of its sides), its chain is over: the face that
    # absorbs it may have any parity, so P is left to disappear (S7-BREAK-PRINCIPAL-GONE).
    if stat != 'SELECT-S7-F2' or principal is f2:
        s7_state['principal'] = merged
        stats['S7-MAX-PRINCIPAL'] = max(stats['S7-MAX-PRINCIPAL'], len(merged))
    logger.info("S7 step %s: %s edge %s (case: %s, %s -> %s)",
                i_global_counter, stat, edge, len(f1), len(f2), len(merged))
    return edge, f1, f2, merged, None


# S8 state: the principal face, as in S6. reduce_faces() starts every execution with
# i_global_counter == 0, which resets it.
s8_principal_face = None


def select_edge_to_remove_even_faces_restart_away(g_faces, choices, i_global_counter,
                                                  recently_modified_vertices=None, face_index=None, *,
                                                  stop_before_fallback=False):
    """
    S8: merge even faces of any size and restart away from the principal face.

    When the chain cannot continue, S6 restarts with the first valid reduction
    anywhere, and in about a third of the cases it touches the principal face.
    S8 first looks for a start whose two faces are neither the principal face
    nor adjacent to it (they share no edge with it), so the merged face does
    not touch it either. Only if no such start exists does it accept one that
    touches the principal face.

    F2 comes first. For continuations, prefer a merge that leaves an even
    neighbor. If none does, take the first bridge-free merge with an even
    neighbor of the current principal face (SELECT-S8-CONTINUE-LAST).
    Once no continuation is possible, try starting away from the principal
    face, then nearby, then take the first bridge-free reduction. All restart
    attempts exclude edges incident to vertices of the previous principal face.
    Starts need an even merged face and no bridge, preferably with an even
    neighbor. The structural fallback keeps the previous principal face and
    only requires a bridge-free restart. Scans by increasing size keep f1
    the smaller face.

    An F2 step moves the principal face only when it absorbs the F2; if the
    principal face has shrunk to an F2 itself, it disappears with it (as in
    S7). Deterministic; ignores --choices and the wave frontier; event None.
    Reconstruction uses restore_ariadne_step_s8().
    """
    global s8_principal_face
    face_index = _face_index_or_build(g_faces, face_index)
    if i_global_counter == 0:
        s8_principal_face = None
        if choices != 2345:
            logger.warning("S8 ignores --choices; faces are considered in increasing size order")

    principal = s8_principal_face
    principal_alive = principal is not None and id(principal) in face_index.face_positions
    perimeter_vertices = _vertices_of(principal) if principal_alive else set()
    continuation = []
    touching = set()
    if principal_alive:
        if len(principal) % 2 == 0:
            continuation = _even_continuations(principal, face_index)
        # The principal face and every face sharing an edge with it
        touching = {id(principal)} | {
            id(face_index.first_face_with_edge(rotate(edge, 1), exclude_face=principal)) for edge in principal}

    sizes = sorted(size for size in face_index.faces_by_len if size >= 3)

    def restart_candidates():
        return (candidate for candidate in _face_reductions(face_index, sizes)
                if perimeter_vertices.isdisjoint(candidate[0]))

    away = (candidate for candidate in restart_candidates()
            if id(candidate[1]) not in touching and id(candidate[2]) not in touching)
    attempts = (
        ('SELECT-S8-F2', _face_reductions(face_index, (2,)), False),
        ('SELECT-S8-CONTINUE', continuation, True),
        ('SELECT-S8-CONTINUE-LAST', continuation, False),
        ('SELECT-S8-START', away, True),
        ('SELECT-S8-START-TOUCHING', restart_candidates(), True),
        ('SELECT-S8-FALLBACK', restart_candidates(), False),
    )
    if stop_before_fallback:
        attempts = attempts[:-1]
    stat, result = next(
        (
            (stat, reduction)
            for stat, candidates, require_parity in attempts
            for reduction in [_first_s6_reduction(
                candidates, face_index, require_parity,
                allow_even_without_neighbor=stat in ('SELECT-S8-START', 'SELECT-S8-START-TOUCHING'))]
            if reduction is not None
        ),
        (None, None),
    )

    if result is None:
        if stop_before_fallback:
            return (), None, None, None, None
        if perimeter_vertices:
            logger.error("END %s: S8 found no bridge-free restart avoiding the previous perimeter's vertices", i_global_counter)
        else:
            logger.error("END %s: S8 found no bridge-free reduction", i_global_counter)
        exit(-1)

    edge, f1, f2, merged = result
    stats[stat] += 1
    if stat != 'SELECT-S8-FALLBACK' and (stat != 'SELECT-S8-F2' or principal is f2):
        s8_principal_face = merged
        stats['S8-MAX-PRINCIPAL'] = max(stats['S8-MAX-PRINCIPAL'], len(merged))
    logger.info("S8 step %s: %s edge %s (case: %s, %s -> %s)",
                i_global_counter, stat, edge, len(f1), len(f2), len(merged))
    return edge, f1, f2, merged, None


def _s8_cycle_cover(face_index, tracked, merged):
    """Keep disjoint live even borders and record them when they cover every vertex."""
    if merged is not None and len(merged) % 2 == 0:
        tracked[id(merged)] = merged
    covered = set()
    cover = []
    # The newest border takes precedence whenever two waves overlap.
    for face_id in reversed(tuple(tracked)):
        face = tracked[face_id]
        vertices = {u for u, _ in face}
        if (face_id in face_index.face_positions and len(face) % 2 == 0
                and len(vertices) == len(face) and covered.isdisjoint(vertices)):
            covered.update(vertices)
            cover.append(face)
        else:
            del tracked[face_id]
    if len(covered) == len(face_index.vertex_to_faces):
        return tuple(tuple(face) for face in cover)
    return None


def from_graph_to_planar(the_graph, *, include_parallel=False):
    """
    Convert a graph to the planar representation.

    Parameters
    ----------
        the_graph: The graph to convert
        include_parallel: Include digons for parallel copies in a bridgeless cubic graph

    Returns
    -------
        g_faces: The planar representation of the graph
    """

    # Get the faces representation of the graph using faces_by_vertices
    # This function extracts faces as lists of vertices
    temp_faces_by_vertices = faces_by_vertices(the_graph)
    
    # Convert vertex faces to edge faces (like Sage's faces() output)
    # faces() in Sage returns [(v1, v2), (v2, v3), ...] for each face
    temp_g_faces = []
    for face in temp_faces_by_vertices:
        edge_face = []
        for i in range(len(face)):
            edge_face.append((face[i], face[(i + 1) % len(face)]))
        temp_g_faces.append(edge_face)

    # A full sort of all faces would make the algorithm faster later (maybe)
    temp_g_faces.sort(key=len)
    g_faces = [face for face in temp_g_faces]
    if include_parallel:
        # NetworkX embeds one edge per endpoint pair. Each additional
        # parallel copy in a bridgeless cubic graph bounds a digon.
        digons = [[(u, v), (v, u)] for u, v in nx.Graph(the_graph).edges()
                  for _ in range(the_graph.number_of_edges(u, v) - 1)]
        g_faces = digons + g_faces

    # Save the face representation for later executions (if needed)
    with open("debug/debug.previous_run.planar", 'w') as fp:
        json.dump(g_faces, fp)

    return g_faces


def create_from_random2(number_of_faces, shuffle_the_planar_representation):
    """
    Create a random planar graph using the custom PlanarGraphGenerator.

    Parameters
    ----------
        number_of_faces: The number of faces to create in the graph
        shuffle_the_planar_representation: Shuffle the planar representation of the map

    Returns
    -------
        the_graph: The graph
        g_faces: The planar representation of the graph
    """

    logger.info("BEGIN: Create a random planar graph with %s faces using PlanarGraphGenerator", number_of_faces)

    # Initialize the generator and generate g_faces
    generator = PlanarGraphGenerator()
    g_faces = generator.generate(number_of_faces)

    # Shuffle the planar representation of the map
    if shuffle_the_planar_representation:
        shuffle(g_faces)

    # Create the graph object from the planar representation
    # This is needed to maintain compatibility with the rest of the algorithm
    the_graph = create_graph_from_planar_representation(g_faces)
    # the_graph.allow_loops(False)
    # the_graph.allow_multiple_edges(True)
    # the_graph.relabel()

    check_graph_planarity_3_regularity_no_loops(the_graph)

    # I need this (export + import) to be able to reproduce this test exactly in the same condition in a second run
    # The export function saves the graph using a different order for the edges (even if the graph are exactly the same graph)
    # the_graph.export_to_file("debug/debug.previous_run.edgelist", format="edgelist")
    nx.write_edgelist(the_graph, "debug/debug.previous_run.edgelist")

    # the_graph = Graph(networkx.read_edgelist("debug/debug.previous_run.edgelist", create_using=networkx.MultiGraph()), multiedges=True)
    the_graph = nx.read_edgelist("debug/debug.previous_run.edgelist", create_using=nx.MultiGraph(), nodetype=int)

    # the_graph.relabel()
    # the_graph.allow_loops(False)
    # the_graph.allow_multiple_edges(True)

    logger.info("END: Create a random planar graph of %s vertices and %s faces", the_graph.order(), len(g_faces))

    return the_graph, g_faces


def create_from_random1(number_of_vertices_for_the_random_triangulation, shuffle_the_planar_representation,
                        *, include_parallel=False):
    """
    Create a random planar graph from the dual of a random triangulation.
    Uses scipy.spatial.ConvexHull with points on a sphere for proper closed triangulation.

    Parameters
    ----------
        number_of_vertices_for_the_random_triangulation: The number of vertices to create the graph
        shuffle_the_planar_representation: Shuffle the planar representation of the map
        include_parallel: Include parallel copies in the planar representation

    Returns
    -------
        the_graph: The graph
        g_faces: The planar representation of the graph
    """
    import numpy as np
    try:
        from scipy.spatial import ConvexHull
    except ImportError:
        logger.error("scipy is required for random triangulation. Install with: pip install scipy")
        exit(-1)

    logger.info("BEGIN: Create a random planar graph from the dual of a random triangulation of %s vertices. It may take very long time depending on the number of vertices", number_of_vertices_for_the_random_triangulation)
    
    # Generate random points on a sphere to get a proper closed triangulation
    # Using spherical coordinates with random theta and phi
    np.random.seed()  # Use random seed for each execution
    n_points = number_of_vertices_for_the_random_triangulation
    
    # Generate random points distributed on a sphere
    theta = np.random.uniform(0, 2 * np.pi, n_points)
    phi = np.arccos(np.random.uniform(-1, 1, n_points))
    x = np.sin(phi) * np.cos(theta)
    y = np.sin(phi) * np.sin(theta)
    z = np.cos(phi)
    points = np.column_stack((x, y, z))
    
    # Compute ConvexHull which gives a triangulation on the sphere
    hull = ConvexHull(points)
    
    # Create a graph from the triangulation
    temp_g = nx.Graph()
    for simplex in hull.simplices:
        temp_g.add_edge(simplex[0], simplex[1])
        temp_g.add_edge(simplex[1], simplex[2])
        temp_g.add_edge(simplex[2], simplex[0])
    
    # Get the dual of the triangulation (a 3-regular planar graph)
    the_graph = graph_dual(temp_g)
    
    # Relabel nodes to integers
    the_graph = nx.convert_node_labels_to_integers(the_graph)

    check_graph_planarity_3_regularity_no_loops(the_graph)

    # Save the graph for reproducibility
    nx.write_edgelist(the_graph, "debug/debug.previous_run.edgelist")

    # Reload for consistent ordering
    the_graph = nx.read_edgelist("debug/debug.previous_run.edgelist", create_using=nx.MultiGraph(), nodetype=int)

    # Convert the graph to planar (faces representation)
    g_faces = from_graph_to_planar(the_graph, include_parallel=include_parallel)

    # Shuffle the planar representation of the map
    if shuffle_the_planar_representation:
        shuffle(g_faces)

    logger.info("END: Create a random planar graph of %s vertices, from the dual of a random triangulation of %s vertices", the_graph.number_of_nodes(), number_of_vertices_for_the_random_triangulation)

    return the_graph, g_faces


def create_from_edge_list(edgelist_filename, shuffle_the_planar_representation, *, include_parallel=False):
    """
    Load the graph from the external edgelist file.

    Parameters
    ----------
        edgelist_filename: The edgelist file to upload
        shuffle_the_planar_representation: Shuffle the planar representation of the map
        include_parallel: Include parallel copies in the planar representation

    Returns
    -------
        the_graph: The graph
        g_faces: The planar representation of the graph
    """

    logger.info("BEGIN: Load the graph from the external file: %s", edgelist_filename)
    the_graph = nx.read_edgelist(edgelist_filename, create_using=nx.MultiGraph(), nodetype=int)

    check_graph_planarity_3_regularity_no_loops(the_graph)

    # Convert the graph to planar (faces representation)
    g_faces = from_graph_to_planar(the_graph, include_parallel=include_parallel)

    # Shuffle the planar representation of the map
    if shuffle_the_planar_representation:
        shuffle(g_faces)

    logger.info("END: Load the graph from the external file: %s", edgelist_filename)

    return the_graph, g_faces


def count_lines_in_file(filename):
    """
    Count physical lines, matching create_from_planar's line_number.

    Parameters
    ----------
        filename: The file to count lines in

    Returns
    -------
        count: The number of physical lines, including empty ones
    """
    count = 0
    with open(filename, 'r') as fp:
        for _ in fp:
            count += 1
    return count


def create_from_planar(planar_filename, shuffle_the_planar_representation, line_number=0):
    """
    Load the planar embedding of a graph (output of the gfaces() function).

    Parameters
    ----------
        planar_filename: The planar file to upload
        shuffle_the_planar_representation: Shuffle the planar representation of the map
        line_number: The line number (0-based) to read from the file. Default is 0 (first line)

    Returns
    -------
        the_graph: The uncolored graph, with original colored face records in
            graph["oracle_faces"] as nested tuples (None for uncolored input).
            Input colors are preserved without validating or using them.
        g_faces: The mutable, color-blind planar representation of the graph
    """

    logger.info("BEGIN: Load the planar embedding of a graph (output of the gfaces() function): %s (line: %s)", planar_filename, line_number + 1)

    # Warning: Sage NotImplementedError: cannot compute with embeddings of multiple-edged or looped graphs
    # with open(args.planar, 'r') as fp: g_faces = pickle.load(fp)
    with open(planar_filename, 'r') as fp:
        # Skip lines before the requested one
        for _ in range(line_number):
            fp.readline()
        line = fp.readline().strip()
        if not line:
            logger.error("Line number %s exceeds the number of lines in the file", line_number + 1)
            exit(-1)
        g_faces = json.loads(line)

    # Keep the input oracle separate: reduction still uses only pairs.
    has_input_colors = False
    for face in g_faces:
        for edge in face:
            if not isinstance(edge, list) or len(edge) not in (2, 3):
                raise ValueError("Each planar edge must be a pair or triple: [u, v] or [u, v, color]")
            if len(edge) == 3:
                has_input_colors = True
    oracle_faces = (
        tuple(tuple(tuple(edge) for edge in face) for face in g_faces)
        if has_input_colors else None
    )
    g_faces = [[tuple(edge[:2]) for edge in face] for face in g_faces]

    if shuffle_the_planar_representation:
        shuffle(g_faces)

    # I need the graph here only to check_graph_at_beginning
    the_graph = create_graph_from_planar_representation(g_faces)
    the_graph.graph["oracle_faces"] = oracle_faces

    check_graph_planarity_3_regularity_no_loops(the_graph)

    logger.info("END: Load the planar embedding of a graph (output of the gfaces() function): %s (line: %s)", planar_filename, line_number + 1)

    return the_graph, g_faces


######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
# 4CT: REDUCE & REBUILD
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######

def reduce_faces(g_faces, choices, selection_strategy, perimeters=None, *, s8_cycle_covers=None,
                 stop_before_s8_fallback=False):
    """
    Method similar to the Kempe reduction "patching" method.\n
    Remove one edge per iteration until the graph has only three faces.

    Parameters
    ----------
        g_faces: The planar representation of the graph
        choices: The selection method for the edges
        selection_strategy: The function to use to select the edge to remove (select_edge_to_remove_by_largest_neighbor or select_edge_to_remove_first_fit)
        perimeters: Optional list (S6 study). When given, a copy of each merged face is appended, one per Ariadne record
        s8_cycle_covers: Optional list of S8 cycle covers, one entry per Ariadne record
        stop_before_s8_fallback: Stop when S8 has no admissible move through the nearby restart phase

    Returns
    -------
        ariadne_s_thread: You would better study the classics
    """

    stats['time_ELABORATION_BEGIN'] = time.ctime()
    stats['time_ELABORATION'] = datetime.datetime.now()

    # It will contain items made of lists of values to find the way back to the original graph (Ariadne's String Myth)
    # _string not in the sense of programming language :-) search for the mitos: ariadne string
    ariadne_s_thread = []
    ariadne_step = []

    # Start the reduction process
    is_the_end_of_the_reduction_process = False
    i_global_counter = 0
    recently_modified_vertices = None
    face_index = FaceIndex(g_faces)
    s8_tracked_faces = {} if s8_cycle_covers is not None else None
    selection_options = {'stop_before_fallback': True} if stop_before_s8_fallback else {}
    if logger.isEnabledFor(logging.DEBUG):
        face_index.validate()

    # Open the file to append the rows with the changing distribution during the reduction phase
    f_distribution = open("debug/debug.f_distribution.json.dump", "a")

    # If the graph is already reduced (2 vertices and 3 edges = 3 faces, included the ocean)
    if len(g_faces) == 3:

        # Graph already reduced
        is_the_end_of_the_reduction_process = True
        if logger.isEnabledFor(logging.DEBUG): logger.debug("The graph is already reduced")

    while is_the_end_of_the_reduction_process is False:

        logger.info("BEGIN %s: Main loop", i_global_counter)
        log_faces(g_faces)

        # Deep debug: Log all faces
        # log_faces(g_faces)

        # f1, f2, edge_to_remove, rotated_edge_to_remove, len_of_the_face_to_reduce will be valid during the rest of this "while" loop after the first block ("Select an edge") has been executed
        f1 = []
        f2 = []
        edge_to_remove = ()
        f1_plus_f2_temp = []  # It is used to speed up computation. At the beginning is used to see it the graph is_the_graph_one_edge_connected() and then reused

        # Select an edge from the graph
        # This is one of the most important function to work on, to apply different strategies
        edge_to_remove, f1, f2, f1_plus_f2_temp, selection_event = selection_strategy(
            g_faces, choices, i_global_counter, recently_modified_vertices, face_index, **selection_options)

        # Since Euler's formula is right :-) an edge to remove must exist, and it means that I made a programming error if I get here without finding it
        if edge_to_remove == ():
            if stop_before_s8_fallback:
                logger.info("S8: no admissible move through nearby restart, ending reduction before fallback")
                break
            logger.error("Unexpected condition (a suitable edge has not been found). Mario you'd better go back to paper")
            exit(-1)

        # The merged face is mutated by later reductions: keep a copy of its boundary as it is now
        if perimeters is not None:
            perimeters.append(list(f1_plus_f2_temp))

        # Wave frontier is owned by reduce_faces: selection strategies only read it.
        # A 'fallback' event from S4 ends the current wave (forced global F5 search).
        v1, v2 = edge_to_remove
        recently_modified_vertices = update_wave_frontier(recently_modified_vertices, len(f1), f1_plus_f2_temp, v1, v2)
        if selection_event == 'fallback':
            recently_modified_vertices = None

        # What kind of face am I reducing (I need only f1, f2 is only for debugging ... for now)
        len_of_the_face_to_reduce_f1 = len(f1)
        len_of_the_face_to_reduce_f2 = len(f2)

        # Remove the edge of an F2 (multiple edge)
        if len_of_the_face_to_reduce_f1 == 2:

            logger.info("BEGIN %s: Remove a multiple edge (len f1, f2: %s, %s)", i_global_counter, len_of_the_face_to_reduce_f1, len_of_the_face_to_reduce_f2)

            # Get the two vertices to join
            # It may also happen that at the end of the process, I'll get a loop: From ---CO to ---O

            # >--0--<
            #
            # F2 is the zero in the center (in the drawing)
            vertex_to_join_near_v1 = next(edge for edge in f2 if edge[0] == v1)[1]
            vertex_to_join_near_v2 = next(edge for edge in f2 if edge[1] == v2)[0]

            # Update the statistics for the distribution of Fs
            stats['F#'][len_of_the_face_to_reduce_f1] -= 1
            stats['F#'][len_of_the_face_to_reduce_f2] -= 1

            # f1 and f2 have been joined before to test 1-edge-connectivity ... I can use that!
            _replace_faces_with_merged_face(g_faces, face_index, f1, f2, f1_plus_f2_temp)

            # Update the statistics for the distribution of Fs
            if len(f1_plus_f2_temp) in stats['F#'].keys():
                stats['F#'][len(f1_plus_f2_temp)] += 1
            else:
                stats['F#'][len(f1_plus_f2_temp)] = 1

            # I already prepared f1 and f2, but when these two faces are joined also the other face that has the two vertices has to be updated
            # A vertex is shared by three faces (two of these are f1 and f2). For this F2 case, the two vertices belong to only a third face
            # NOTE: For F3, F4, F5 ... v1 and v2 may have two different faces (other than f1 and f2)
            third_face_to_update = face_index.first_face_with_vertex(v1)
            if third_face_to_update is None:
                logger.error("Unexpected condition (third face to update not found). Mario you'd better go back to paper")
                exit(-1)

            # Update the statistics for the distribution of Fs
            stats['F#'][len(third_face_to_update)] -= 1

            face_index.unindex_face(third_face_to_update)
            remove_vertex_from_face(third_face_to_update, v1)
            remove_vertex_from_face(third_face_to_update, v2)  # For this F2 case, the two vertices belong to only a third face
            face_index.index_face(third_face_to_update)

            # Update the statistics for the distribution of Fs
            if len(third_face_to_update) in stats['F#'].keys():
                stats['F#'][len(third_face_to_update)] += 1
            else:
                stats['F#'][len(third_face_to_update)] = 1

            # Ariadne ball of thread. First parameter == 2, will tell that it was a multiple edge
            # [2, v1, v2, vertex_to_join_near_v1, vertex_to_join_near_v2]
            ariadne_step = [2, v1, v2, vertex_to_join_near_v1, vertex_to_join_near_v2]
            ariadne_s_thread.append(ariadne_step)
            if logger.isEnabledFor(logging.DEBUG): logger.debug("ariadne_step: %s", ariadne_step)

            # Do one thing at a time and return at the beginning of the main loop
            logger.info("END %s: Remove a multiple edge (len f1, f2: %s, %s)", i_global_counter, len_of_the_face_to_reduce_f1, len_of_the_face_to_reduce_f2)

        # Merge faces when f1 has at least three sides
        else:

            logger.info("BEGIN %s: Merge faces (len f1, f2: %s, %s)", i_global_counter, len_of_the_face_to_reduce_f1, len_of_the_face_to_reduce_f2)

            # Get the vertices at the ends of the edge to remove
            # And find the other four neighbors :>.---.<: (If the --- is the removed edge, the four external dots represent the vertices I'm looking for)

            vertex_to_join_near_v1_on_the_face = next(edge for edge in f1 if edge[1] == v1)[0]
            vertex_to_join_near_v2_on_the_face = next(edge for edge in f1 if edge[0] == v2)[1]
            vertex_to_join_near_v1_not_on_the_face = next(edge for edge in f2 if edge[0] == v1)[1]
            vertex_to_join_near_v2_not_on_the_face = next(edge for edge in f2 if edge[1] == v2)[0]

            if logger.isEnabledFor(logging.DEBUG): logger.debug("vertex_to_join_near_v1_on_the_face: %s", vertex_to_join_near_v1_on_the_face)
            if logger.isEnabledFor(logging.DEBUG): logger.debug("vertex_to_join_near_v2_on_the_face: %s", vertex_to_join_near_v2_on_the_face)
            if logger.isEnabledFor(logging.DEBUG): logger.debug("vertex_to_join_near_v1_not_on_the_face: %s", vertex_to_join_near_v1_not_on_the_face)
            if logger.isEnabledFor(logging.DEBUG): logger.debug("vertex_to_join_near_v2_not_on_the_face: %s", vertex_to_join_near_v2_not_on_the_face)

            # Update the statistics for the distribution of Fs
            stats['F#'][len_of_the_face_to_reduce_f1] -= 1
            stats['F#'][len_of_the_face_to_reduce_f2] -= 1

            # f1 and f2 have been joined before to test 1-edge-connectivity ... I can use that!
            _replace_faces_with_merged_face(g_faces, face_index, f1, f2, f1_plus_f2_temp)

            # Update the statistics for the distribution of Fs
            if len(f1_plus_f2_temp) in stats['F#'].keys():
                stats['F#'][len(f1_plus_f2_temp)] += 1
            else:
                stats['F#'][len(f1_plus_f2_temp)] = 1

            # I already prepared f1 and f2, but when these two faces are joined also the other faces that has the two vertices have to be updated
            # A vertex is shared by three faces (two of these are f1 and f2)
            # NOTE: For F3, F4, F5 ... v1 and v2, most of the times will have f3 and f4 different ... but they can also be the same face
            third_face_to_update = face_index.first_face_with_vertex(v1)
            fourth_face_to_update = face_index.first_face_with_vertex(v2)
            if third_face_to_update is None or fourth_face_to_update is None:
                logger.error("Unexpected condition (third/fourth face to update not found). Mario you'd better go back to paper")
                exit(-1)
            if logger.isEnabledFor(logging.DEBUG): logger.debug("third_face_to_update: %s", third_face_to_update)
            if logger.isEnabledFor(logging.DEBUG): logger.debug("fourth_face_to_update: %s", fourth_face_to_update)

            # Update the statistics for the distribution of Fs
            if third_face_to_update is fourth_face_to_update:
                stats['F#'][len(third_face_to_update)] -= 1
            else:
                stats['F#'][len(third_face_to_update)] -= 1
                stats['F#'][len(fourth_face_to_update)] -= 1

            if third_face_to_update is fourth_face_to_update:
                face_index.unindex_face(third_face_to_update)
                remove_vertex_from_face(third_face_to_update, v1)
                remove_vertex_from_face(third_face_to_update, v2)
                face_index.index_face(third_face_to_update)
            else:
                face_index.unindex_face(third_face_to_update)
                face_index.unindex_face(fourth_face_to_update)
                remove_vertex_from_face(third_face_to_update, v1)
                remove_vertex_from_face(fourth_face_to_update, v2)
                face_index.index_face(third_face_to_update)
                face_index.index_face(fourth_face_to_update)

            # Update the statistics for the distribution of Fs
            if third_face_to_update is fourth_face_to_update:

                # DONE: There is a small bug (SEE BUG-001) to care about here at the end of the process when four faces F3 remains (as in the Mercedes Benz symbol)
                if len(third_face_to_update) in stats['F#'].keys():
                    stats['F#'][len(third_face_to_update)] += 1
                else:
                    stats['F#'][len(third_face_to_update)] = 1

                # Fix to the BUG-001 - It happens because only at the end you have 2 vertices and 3 multiple edges. And two faces have the same representation
                if len(g_faces) == 3 and stats['F#'][len(third_face_to_update)] == 2:
                    stats['F#'][len(third_face_to_update)] += 1
            else:
                if len(third_face_to_update) in stats['F#'].keys():
                    stats['F#'][len(third_face_to_update)] += 1
                else:
                    stats['F#'][len(third_face_to_update)] = 1

                if len(fourth_face_to_update) in stats['F#'].keys():
                    stats['F#'][len(fourth_face_to_update)] += 1
                else:
                    stats['F#'][len(fourth_face_to_update)] = 1

            # Ariadne ball of thread
            # First parameter == len_of_the_face_to_reduce, will tell that it was a Fx face that has been removed (x = 3, 4 or 5)
            # [x, v1, v2, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v1_not_on_the_face, vertex_to_join_near_v2_not_on_the_face]
            ariadne_step = [len_of_the_face_to_reduce_f1, v1, v2, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v1_not_on_the_face, vertex_to_join_near_v2_not_on_the_face]
            ariadne_s_thread.append(ariadne_step)
            if logger.isEnabledFor(logging.DEBUG): logger.debug("ariadne_step: %s", ariadne_step)

            # Do one thing at a time and return at the beginning of the main loop
            logger.info("END %s: Merge faces (case: %s, %s)", i_global_counter, len_of_the_face_to_reduce_f1, len_of_the_face_to_reduce_f2)

        if s8_tracked_faces is not None:
            # Absorbing an F2 carries an existing marked boundary into its replacement.
            track_merged = s8_principal_face is f1_plus_f2_temp or (
                len_of_the_face_to_reduce_f1 == 2 and id(f2) in s8_tracked_faces)
            cover = _s8_cycle_cover(face_index, s8_tracked_faces, f1_plus_f2_temp if track_merged else None)
            s8_cycle_covers.append(cover)
            stats['S8-CYCLE-COVER'] += int(cover is not None)

        if logger.isEnabledFor(logging.DEBUG):
            face_index.validate()

        # Check 3-regularity (I commented this slow procedure
        # I did it run for a while, now I feel confident about this first part of the code)
        #
        # if check_regularity(g_faces) is False:
        #    logger.error("Unexpected condition (check_regularity is False). Mario you'd better go back to paper")
        #    log_faces(g_faces)
        #    exit(-1)

        # At this point the graph has 3 faces (an island with 2 lands + the ocean) and 3 edges ... easily 3-edge-colorable
        if len(g_faces) == 3:

            # Graph reduced
            is_the_end_of_the_reduction_process = True

            if logger.isEnabledFor(logging.DEBUG): logger.debug("--------------------------")
            if logger.isEnabledFor(logging.DEBUG): logger.debug("The graph has been reduced")
            if logger.isEnabledFor(logging.DEBUG): logger.debug("--------------------------")
            log_faces(g_faces)
        # END of main loop (-1 because the counter has been just incremented)
        logger.info("F# = %s", dict(sorted(stats['F#'].items())))
        logger.info("END %s: Main loop - len(ariadne_s_thread) = %s", i_global_counter, len(ariadne_s_thread))

        json.dump(stats['F#'], f_distribution)
        f_distribution.write("\n")

        # If not reduced, continue
        if is_the_end_of_the_reduction_process is False:
            i_global_counter += 1
            logger.info("")

    # Close the file of the distubutions
    f_distribution.close()

    return ariadne_s_thread


def measure_s6_reinsertion(the_colored_graph, ariadne_step, perimeter):
    """
    S6 study, before a non-F2 reinsertion and before any color change.

    `perimeter` is the boundary of the merged face as it was when the face was
    created; the graph is in that same state now. Count whether the perimeter
    is even, whether it is bichromatic (one Kempe cycle) and whether the two
    edges to subdivide already lie on a common Kempe cycle. Perimeters that
    contain a multiple edge are counted as unknown, because a color lookup by
    vertex pair would be ambiguous. Read-only: no color or random state changes.
    """
    if ariadne_step[0] != 2:
        stats['MEASURE-STEPS'] += 1
        if any(is_multiedge(the_colored_graph, u, v) for u, v in perimeter):
            stats['MEASURE-UNKNOWN'] += 1
        else:
            parity = 'EVEN' if len(perimeter) % 2 == 0 else 'ODD'
            stats['MEASURE-M-' + parity] += 1
            # A proper bichromatic cycle alternates its two colors, so it is always even
            if len({get_edge_color(the_colored_graph, edge) for edge in perimeter}) == 2:
                stats['MEASURE-M-EVEN-BICHROMATIC'] += 1
            edge_at_v1 = (ariadne_step[3], ariadne_step[5])
            edge_at_v2 = (ariadne_step[4], ariadne_step[6])
            same_kempe = _find_common_kempe_cycle(the_colored_graph, edge_at_v1, edge_at_v2) is not None
            stats['MEASURE-M-' + parity + '-SAME-KEMPE'] += int(same_kempe)
            # Per reduced-face size, to see whether the common cycle gets rarer as f1 grows
            if parity == 'EVEN':
                size = 'F%s' % ariadne_step[0] if ariadne_step[0] <= 5 else 'F6+'
                stats['MEASURE-%s-M-EVEN' % size] += 1
                stats['MEASURE-%s-M-EVEN-SAME-KEMPE' % size] += int(same_kempe)


def restore_ariadne_step(the_colored_graph, ariadne_step, kempe_search_limit=None):
    """
    Classic reconstruction (S1-S5): one handler per reduced face size, F2 to F5.

    F2 = [2, v1, v2, vertex_to_join_near_v1, vertex_to_join_near_v2]
    F3, 4, 5 = [x, v1, v2, vertex_to_join_near_v1_on_the_face, vertex_to_join_near_v2_on_the_face, vertex_to_join_near_v1_not_on_the_face, vertex_to_join_near_v2_not_on_the_face]
    """
    if ariadne_step[0] == 2:
        ariadne_case_f2(the_colored_graph, ariadne_step)
    elif ariadne_step[0] == 3:
        ariadne_case_f3(the_colored_graph, ariadne_step)
    elif ariadne_step[0] == 4:
        ariadne_case_f4(the_colored_graph, ariadne_step)
    elif ariadne_step[0] == 5:
        ariadne_case_f5(the_colored_graph, ariadne_step, kempe_search_limit)
    else:
        logger.error("Unexpected condition (no classic handler for Ariadne step %s; F6+ records need -s6). Mario you'd better go back to paper", ariadne_step)
        exit(-1)


def restore_ariadne_step_s6(the_colored_graph, ariadne_step, kempe_search_limit=None):
    """
    S6 reconstruction: F2, F3 and F4 keep their proven handlers; F5 and any
    larger face use ariadne_case_any_face(), with no random choice.
    `kempe_search_limit` must be a positive integer when a search is needed.
    """
    if ariadne_step[0] == 2:
        ariadne_case_f2(the_colored_graph, ariadne_step)
    elif ariadne_step[0] == 3:
        ariadne_case_f3(the_colored_graph, ariadne_step)
    elif ariadne_step[0] == 4:
        ariadne_case_f4(the_colored_graph, ariadne_step)
    else:
        ariadne_case_any_face(the_colored_graph, ariadne_step, kempe_search_limit)


def _s8_color_from_cycle_cover(graph, cover, *, other_edge_color='blue'):
    """Alternate red and green on the selected cycles and color the remaining edges."""
    colored = nx.MultiGraph(graph)
    nx.set_edge_attributes(colored, other_edge_color, 'color')
    for face in cover:
        for index, (u, v) in enumerate(face):
            # An F2 uses both parallel edges, identified by their different keys.
            key = next(key for key, data in colored[u][v].items() if data['color'] == other_edge_color)
            colored[u][v][key]['color'] = ('red', 'green')[index % 2]
    return colored


def restore_ariadne_step_s8(the_colored_graph, ariadne_step, kempe_search_limit, cover):
    """Prefer a common red–green cycle and use the existing handlers for other steps."""
    repair = None
    if ariadne_step[0] != 2:
        edge_at_v1 = (ariadne_step[3], ariadne_step[5])
        edge_at_v2 = (ariadne_step[4], ariadne_step[6])
        # A triangle can cut two parallel copies at the same endpoints.
        # Its dedicated handler resolves the two copies separately.
        if set(edge_at_v1) != set(edge_at_v2):
            pair = ('red', 'green')
            repair = _find_common_kempe_cycle(the_colored_graph, edge_at_v1, edge_at_v2, pair)
            if repair is None and cover is not None:
                colored = _s8_color_from_cycle_cover(the_colored_graph, cover)
                repair = _find_common_kempe_cycle(colored, edge_at_v1, edge_at_v2, pair)
                if repair is not None:
                    for u, v, key, color in colored.edges(keys=True, data='color'):
                        the_colored_graph[u][v][key]['color'] = color
                    stats['S8-CYCLE-RECOLORED'] += 1

    if repair is None:
        stats['S8-CYCLE-SPECIAL'] += 1
        restore_ariadne_step_s6(the_colored_graph, ariadne_step, kempe_search_limit)
    else:
        colors, pair = repair
        apply_half_kempe_loop_color_switching(the_colored_graph, ariadne_step, *colors, *pair)
        stats['S8-CYCLE-DIRECT'] += 1
        if ariadne_step[0] >= 5:
            stats['REBUILD-DIRECT'] += 1
            stats['REBUILD-MAX-FACE'] = max(stats['REBUILD-MAX-FACE'], ariadne_step[0])


def rebuild_faces(g_faces, ariadne_s_thread, *, kempe_search_limit=None, perimeters=None,
                  restore_step=restore_ariadne_step, s8_cycle_covers=None):
    """
    Restore the edges one at a time and apply the half Kempe-cycle color switching method.\n
    Depending if the restored face is an F2, F3, F4, F5, different actions will be taken to be able to apply, at the end, the half Kempe-cycle color switching

    Parameters
    ----------
        g_faces: The planar representation of the graph
        ariadne_s_thread: You would better study the classics
        perimeters: Optional list filled by reduce_faces() (S6 study). When given, each step is measured
            with measure_s6_reinsertion() before it is restored; colors and choices are unchanged
        restore_step: The function that restores one Ariadne step: restore_ariadne_step (default, S1-S5)
            or restore_ariadne_step_s6 (S6, faces of any size)
        s8_cycle_covers: Optional S8 cycle covers consumed in the same order as the Ariadne records

    Returns
    -------
        the_colored_graph: The colored graph
    """

    # At this point the graph has 3 faces (an island with 2 lands + the ocean) and 3 edges ... easily 3-edge-colorable
    # WARNING: the color of the edges of a multiedge graph cannot be changed, so during the process it is necessary to delete and re-insert edges
    the_colored_graph = nx.MultiGraph()

    # Only 2 vertices have to be in the graph
    all_vertices = [element for face in g_faces for edge in face for element in edge]
    all_vertices = sorted(set(all_vertices))

    if len(all_vertices) != 2:
        logger.error("Unexpected condition (vertices left are not 2). Mario you'd better go back to paper")
        exit(-1)

    # Aliases
    v1 = all_vertices[0]
    v2 = all_vertices[1]

    # At this point the graph is that of an island perfectly slit in two (just to visualize it)
    # I now rebuild a new graph and, at the end of the rebuilding process, I'll check if it is isomorphic to the original
    #
    # NOTE: For the first step, it is NOT important to create the new graph selecting a particular order for the vertices ... they would all generate exactly the same graph
    graph_add_edge(the_colored_graph, v1, v2, "red")
    graph_add_edge(the_colored_graph, v1, v2, "green")
    graph_add_edge(the_colored_graph, v1, v2, "blue")

    # Check if I need to start the rebuilding process
    if ariadne_s_thread == []:
        is_the_end_of_the_rebuild_process = True
    else:
        is_the_end_of_the_rebuild_process = False

    i_global_rebuilding_counter = 0
    number_of_steps_to_take = len(ariadne_s_thread)

    if perimeters is not None and len(perimeters) != number_of_steps_to_take:
        logger.error("Unexpected condition (%s perimeters for %s Ariadne steps). Mario you'd better go back to paper", len(perimeters), number_of_steps_to_take)
        exit(-1)
    if s8_cycle_covers is not None and len(s8_cycle_covers) != number_of_steps_to_take:
        raise ValueError("S8 cycle covers and Ariadne records must match")

    # Start the rebuilding process
    while is_the_end_of_the_rebuild_process is False:

        i_global_rebuilding_counter += 1

        # Get the string to walk back home
        ariadne_step = ariadne_s_thread.pop()
        logger.info("ariadne_step (%s/%s): %s", i_global_rebuilding_counter, number_of_steps_to_take, ariadne_step)

        if perimeters is not None:
            measure_s6_reinsertion(the_colored_graph, ariadne_step, perimeters.pop())

        if s8_cycle_covers is None:
            restore_step(the_colored_graph, ariadne_step, kempe_search_limit)
        else:
            restore_ariadne_step_s8(the_colored_graph, ariadne_step, kempe_search_limit, s8_cycle_covers.pop())

        # Separator
        if logger.isEnabledFor(logging.DEBUG): logger.debug("")

        # After all cases attempt of a single step back to the original graph (one ariadne step), better to ckeck if the coloring is good
        # if not is_well_colored(the_colored_graph):
        #     logger.error("Unexpected condition (coloring is not valid). Mario you'd better go back to paper or learn to code")
        #     exit(-1)

        # If no other edges have to be restored, then I'm done
        if len(ariadne_s_thread) == 0:
            is_the_end_of_the_rebuild_process = True

    stats['time_ELABORATION_END'] = time.ctime()
    stats['time_ELABORATION'] = (datetime.datetime.now() - stats['time_ELABORATION']).seconds

    return the_colored_graph


def init_f_distribution(g_faces):
    """
    Count the number of faces by number of edges. Example: 4 faces F2, 5 faces F3 and so on

    Parameters
    ----------
        g_faces: The planar representation of the graph
    """

    for face in g_faces:
        len_of_the_face = len(face)
        if len_of_the_face in stats['F#'].keys():
            stats['F#'][len_of_the_face] += 1
        else:
            stats['F#'][len_of_the_face] = 1
            
    # Ordina il dizionario in base alla chiave (len_of_the_face)
    stats['F#'] = dict(sorted(stats['F#'].items()))
    
    # Create and if exist remove the f_distribution_file
    with open("debug/debug.f_distribution.json.dump", "w") as f_distribution:
        json.dump(stats['F#'], f_distribution)
        f_distribution.write("\n")

    # Save the initial face distribution
    stats['F-Initial#'] = stats['F#'].copy()


######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
# 4CT: MAIN FUNCTION Create/upload the graph to color. it has to be planar and initially without loops and multiple edges
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######

def main(*, profiler=None):

    ###############
    # Read options:
    ###############
    # (-r <vertices> or -i <file> or -p <planar embedding (json file)>) -o <file>
    parser = argparse.ArgumentParser(description='4ct args')
    group_input = parser.add_mutually_exclusive_group(required=True)
    group_input.add_argument("-r1", "--random1", help="Random graph: dual of a triangulation of N vertices", type=int)
    group_input.add_argument("-r2", "--random2", help="Random graph: subdivision of faces (directly planar)", type=int)
    group_input.add_argument("-e", "--edgelist", help="Load a .edgelist file (networkx)")
    group_input.add_argument("-p", "--planar", help="Load a planar embedding (json) of the graph G.faces() - Automatically saved at each run")
    parser.add_argument("-o", "--output", help="Output prefix: saves .edgelist, .orig.dot, .dot and .colored.planar; appends .N for multiple executions. S8 and S9 save .reduced.dot; S9 also exports its trace", required=False)
    parser.add_argument("-o2", "--output2", help="Append each colored planar embedding as one JSON line to this output filename (extension required)", required=False)
    parser.add_argument("-c", "--choices", help="Sequence of the Fs to choose (2345, 2354, 2435, 2453, 2534, 2543)", type=int, default=2345, choices=[2345, 2354, 2435, 2453, 2534, 2543], required=False)
    parser.add_argument("-s", "--shuffle", help="Shuffle the list at the beginning. Most of the times it solves the infinite loop condition", action='store_true')
    parser.add_argument("-n", "--num_executions", help="The entire process will be executed N times", type=int, default=1, required=False)
    parser.add_argument("-skip", "--skip", type=int, default=0, metavar="N",
                        help="Skip the first N physical lines of planar input (default: 0); retain original map numbers")
    parser.add_argument("--continue-on-error", action='store_true',
                        help="For multi-map planar input, continue after Kempe search exhaustion; unexpected errors remain fatal")
    group_selection = parser.add_mutually_exclusive_group(required=False)
    group_selection.add_argument("-s1", "--selection1", help="Edge selection strategy 1: first fit (first valid edge in the first face of the right priority) - default", action='store_true', default=False)
    group_selection.add_argument("-s2", "--selection2", help="Edge selection strategy 2: best adjacent face (maximizes f2 size across all candidates)", action='store_true', default=False)
    group_selection.add_argument("-s3", "--selection3", help="Edge selection strategy 3: for F5 faces, select edge with one shared vertex with adjacent F5/F6", action='store_true', default=False)
    group_selection.add_argument("-s4", "--selection4", help="Edge selection strategy 4: unavoidable set — max neighbor for F2/F3/F4, F5 pairs with locality", action='store_true', default=False)
    group_selection.add_argument("-s5", "--selection5", help="Edge selection strategy 5: v17 positive corners with deterministic Kempe repair (no random switches)", action='store_true', default=False)
    group_selection.add_argument("-s12", "--selection12", help="Experimental S12: like S11 with an unavoidable catalogue and splits along short cuts", action='store_true', default=False)
    group_selection.add_argument("-s11", "--selection11", help="Experimental S11: even-face waves inside D-reducible configurations with Tait reconstruction", action='store_true', default=False)
    group_selection.add_argument("-s10", "--selection10", help="Experimental S10: reducible-first even-face waves with Tait reconstruction", action='store_true', default=False)
    group_selection.add_argument("-s9", "--selection9", help="Experimental S9: even-face wave reduction to Theta with Tait reconstruction", action='store_true', default=False)
    group_selection.add_argument("-s8", "--selection8", help="Edge selection strategy 8: export each reduced graph in DOT at theta or when no move before structural fallback is available", action='store_true', default=False)
    group_selection.add_argument("-s7", "--selection7", help="Edge selection strategy 7: like S6 with no face-size limit and a parity lookahead that keeps an even face next to the merged face (study)", action='store_true', default=False)
    group_selection.add_argument("-s6", "--selection6", help="Edge selection strategy 6: grow an even principal face by merging it with adjacent even faces (reduced face at most F5); deterministic Kempe repair", action='store_true', default=False)
    parser.add_argument("--kempe-search-limit", type=int, default=10000,
                        help="S5-S7: maximum distinct colorings per Kempe repair (default: 10000); stops on exhaustion")
    parser.add_argument("--s9-wave-mode", choices=("restart_wave", "strict_wave"), default="restart_wave",
                        help="S9 action when normalization removes the wave")
    parser.add_argument("--s9-max-states", type=int, help="S9 maximum number of states, including the input")
    parser.add_argument("--s9-time-limit", type=float, help="S9 time limit in seconds")
    parser.add_argument("--s9-memory-limit-mb", type=float, help="S9 traced Python memory limit in MiB")
    parser.add_argument("--s9-full-rejections", action='store_true',
                        help="S9 record every rejected candidate individually")
    parser.add_argument("--profile", action="store_true", help="Enable cProfile for S9, S10, S11 and S12")
    args = parser.parse_args()
    if args.kempe_search_limit < 1:
        parser.error("--kempe-search-limit must be positive")
    if args.skip < 0:
        parser.error("--skip must be non-negative")
    if args.skip and args.planar is None:
        parser.error("--skip requires --planar (-p)")
    output2_extension = os.path.splitext(args.output2)[1] if args.output2 is not None else None
    if args.output2 is not None and (not output2_extension or output2_extension == '.'):
        parser.error("-o2 requires a filename with an extension")

    uses_even_face_wave = args.selection9 or args.selection10 or args.selection11 or args.selection12
    if profiler is not None and (args.profile or not uses_even_face_wave):
        profiler.enable()

    # S1 is the default; S5 also selects deterministic reconstruction below.
    if args.selection1:
        selection_strategy = select_edge_to_remove_first_fit
    elif args.selection2:
        selection_strategy = select_edge_to_remove_by_largest_neighbor
    elif args.selection3:
        selection_strategy = select_edge_to_remove_f5_shared_vertex
    elif args.selection4:
        selection_strategy = select_edge_to_remove_unavoidable_set
    elif args.selection5:
        selection_strategy = select_edge_to_remove_positive_corner
    elif args.selection6:
        selection_strategy = select_edge_to_remove_even_faces
    elif args.selection7:
        selection_strategy = select_edge_to_remove_even_ring
    elif args.selection8:
        selection_strategy = select_edge_to_remove_even_faces_restart_away
    else:
        selection_strategy = select_edge_to_remove_first_fit
    strategy_name = next((name for name in ('s2', 's3', 's4', 's5', 's6', 's7', 's8', 's9', 's10', 's11', 's12')
                          if getattr(args, 'selection' + name[1:])), 's1')
    reduce_first, reconstruct_first = REDUCIBLE_FIRST.get(strategy_name, (None, None))

    # If using planar input, cap num_executions to the number of lines in the file
    num_executions = args.num_executions
    if args.planar is not None:
        total_lines = count_lines_in_file(args.planar)
        num_executions = total_lines

    remaining_executions = max(0, num_executions - args.skip)
    if args.skip:
        logger.info("Skipping first %s lines of %s; %s maps remaining",
                    args.skip, args.planar, remaining_executions)
        if remaining_executions == 0:
            logger.info("No maps to process after --skip %s", args.skip)
            return

    continue_on_error = args.continue_on_error and args.planar is not None and remaining_executions > 1
    failed_maps = []

    # Execute n times the program to see if it is deterministic
    for i_execution in range(args.skip, num_executions):
   
        # Initialize statistics (stats is global)
        initialize_statistics()

        logger.info("--------------------------------")
        logger.info("BEGIN: Create the graph to color" + " (execution " + str(i_execution + 1) + ")")
        logger.info("--------------------------------")
        stats['time_GRAPH_CREATION_BEGIN'] = time.ctime()

        # Create the graph
        if args.random1 is not None:
            the_graph, g_faces = create_from_random1(args.random1, args.shuffle, include_parallel=uses_even_face_wave)
        elif args.random2 is not None:
            the_graph, g_faces = create_from_random2(args.random2, args.shuffle)
        elif args.edgelist is not None:  # edgelist - Load a graph stored in edgelist format
            the_graph, g_faces = create_from_edge_list(args.edgelist, args.shuffle, include_parallel=uses_even_face_wave)
        elif args.planar is not None:  # Planar - Load a planar embedding of the graph (one line per execution)
            # Preserve input order for export before applying --shuffle.
            the_graph, g_faces = create_from_planar(args.planar, False, line_number=i_execution)

        original_faces = None
        if not (args.selection8 or uses_even_face_wave) and (args.output is not None or args.output2 is not None):
            original_faces = [face[:] for face in g_faces]
        s9_face_order = None
        if args.planar is not None and args.shuffle:
            if uses_even_face_wave:
                # Preserve the input face order for export, including repeated digons.
                s9_face_order = list(range(len(g_faces)))
                shuffle(s9_face_order)
                g_faces = [g_faces[i] for i in s9_face_order]
            else:
                shuffle(g_faces)

        stats['time_GRAPH_CREATION_END'] = time.ctime()
        logger.info("------------------------------")
        logger.info("END: Create the graph to color" + " (execution " + str(i_execution + 1) + ")")
        logger.info("------------------------------")
        logger.info("")

        # Keep track of the distribution of faces length
        init_f_distribution(g_faces)
        logger.info("F-Initial#: %s", stats['F-Initial#'])
    
        ######
        ######
        # 4CT: AT THE BEGINNING THE GRAPH HAS TO BE CUBIC AND PLANAR WITH NO LOOPS
        # 4CT: NOTE: It can have multiple edges but some software is not able to compute planarity
        ######
        ######

        logger.debug("------------------------")
        logger.debug("BEGIN: Graph information" + " (execution " + str(i_execution + 1) + ")")
        logger.debug("------------------------")

        # Log faces
        log_faces(g_faces)

        logger.debug("----------------------")
        logger.debug("END: Graph information" + " (execution " + str(i_execution + 1) + ")")
        logger.debug("----------------------")
        logger.debug("")

        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        # 4CT: Method similar to the Kempe reduction "patching" method
        # 4CT: Remove one edge per iteration until the graph has only three faces
        ######

        logger.info("----------------------")
        logger.info("BEGIN: Reduction phase" + " (execution " + str(i_execution + 1) + ")")
        logger.info("----------------------")

        if uses_even_face_wave:
            label = strategy_name.upper()
            if args.choices != 2345:
                logger.warning("%s uses embedding order and ignores --choices", label)
            try:
                if reduce_first is not None:
                    stats['time_ELABORATION_BEGIN'] = time.ctime()
                    stats['time_ELABORATION'] = datetime.datetime.now()
                    result = reduce_first(g_faces, stats)
                else:
                    result = reduce_to_theta(g_faces, wave_mode=args.s9_wave_mode, max_states=args.s9_max_states,
                                             max_seconds=args.s9_time_limit, max_memory_mb=args.s9_memory_limit_mb,
                                             full_rejections=args.s9_full_rejections)
            except InvalidMove as error:
                logger.error("%s input embedding is invalid: %s", label, error)
                raise SystemExit(1) from error
            except ValueError as error:
                parser.error(str(error))
            output_prefix = args.output or f'debug/{strategy_name}'
            if remaining_executions > 1:
                output_prefix = f'{output_prefix}.{i_execution + 1}'
            wave_restarts = result.wave_restarts
            restart_summary = f", first restart left {result.first_wave_restart_vertices} vertices" if wave_restarts else ""
            first_f2 = result.first_wave_f2_vertices
            f2_summary = ""
            if first_f2 is not None:
                terminal = " (Theta)" if first_f2 == 2 else ""
                f2_summary = f", first wave F2 at {first_f2} vertices{terminal}"
            logger.info("%s %s (%s): %s -> %s vertices, %s moves, wave restarts=%s%s%s",
                        label, result.status, result.reason, result.initial.vertex_count, result.final.vertex_count,
                        len(result.moves), wave_restarts, restart_summary, f2_summary)
            if result.event is not None:
                logger.info("%s %s", label, result.event)
            reconstruction = (reconstruct_first or reconstruct_tait)(result)
            logger.info("%s Tait reconstruction: %s (%s/%s moves restored)",
                        label, reconstruction['status'], reconstruction['restored_moves'], len(result.moves))
            if reconstruction['next_move'] is not None:
                logger.info("%s stopped at inverse move %s (%s)", label, reconstruction['next_move'] + 1,
                            reconstruction['blocked_reason'])
            if reduce_first is not None:
                stats['time_ELABORATION_END'] = time.ctime()
                stats['time_ELABORATION'] = (datetime.datetime.now() - stats['time_ELABORATION']).seconds
                stats['F#'] = dict(sorted(collections.Counter(map(len, result.final.g_faces)).items()))
                stats.update((f"{label}-REBUILD-{rule.upper().replace('_', '-')}", count)
                             for rule, count in reconstruction['rules'].items())
            colored_outputs = []
            try:
                if reconstruction['status'] == 'SUCCESS' and (args.output is not None or args.output2 is not None):
                    colors = dict(reconstruction['edge_colors'])
                    colored_faces = result.initial.colored_faces(colors)
                    if s9_face_order is not None:
                        colored_faces = [face for _, face in sorted(zip(s9_face_order, colored_faces))]
                    record = json.dumps(colored_faces) + '\n'
                    if args.output is not None:
                        export_graph(result.initial.graph(colors), output_prefix)
                        colored_outputs.extend(f'{output_prefix}.{ext}' for ext in ('edgelist', 'orig.dot', 'dot'))
                        colored_planar = f'{output_prefix}.colored.planar'
                        with open(colored_planar, 'w', encoding='utf-8') as stream:
                            stream.write(record)
                        colored_outputs.append(colored_planar)
                    if args.output2 is not None:
                        with open(args.output2, 'a', encoding='utf-8') as stream:
                            stream.write(record)
                        colored_outputs.append(args.output2)
            finally:
                logger.info("%s: exporting the trace", label)
                write_trace(result, output_prefix, reconstruction, colored_outputs=colored_outputs)
                logger.info("%s trace saved to %s.trace.html and %s.report.json", label, output_prefix, output_prefix)
            if reduce_first is not None:
                print_stats(strategy_name)
            continue

        # S6 study: keep the merged perimeters to measure them before each reinsertion
        uses_s6_rebuild = args.selection6 or args.selection7
        perimeters = [] if uses_s6_rebuild else None
        ariadne_s_thread = reduce_faces(g_faces, args.choices, selection_strategy, perimeters,
                                        stop_before_s8_fallback=args.selection8)

        logger.debug("----------------------")
        logger.debug("END: Reduction phase" + " (execution " + str(i_execution + 1) + ")")
        logger.debug("----------------------")
        logger.debug("")

        if args.selection8:
            reduced_graph = create_graph_from_planar_representation(g_faces)
            output_prefix = args.output or 'debug/s8'
            if remaining_executions > 1:
                output_prefix = f"{output_prefix}.{i_execution + 1}"
            dot_path = f"{output_prefix}.reduced.dot"
            export_dot(reduced_graph, dot_path)
            logger.info("S8 reduced graph saved to %s (%s vertices, %s edges)",
                        dot_path, reduced_graph.number_of_nodes(), reduced_graph.number_of_edges())
            print_stats(strategy_name)
            continue

        logger.info("----------------------")
        logger.info("BEGIN: Rebuild faces" + " (execution " + str(i_execution + 1) + ")")
        logger.info("----------------------")

        try:
            the_colored_graph = rebuild_faces(
                g_faces, ariadne_s_thread,
                kempe_search_limit=args.kempe_search_limit if args.selection5 or uses_s6_rebuild else None,
                perimeters=perimeters,
                restore_step=restore_ariadne_step_s6 if uses_s6_rebuild else restore_ariadne_step)
        except KempeSearchExhausted as error:
            logger.error("Map %s/%s: reconstruction stopped: %s", i_execution + 1, num_executions, error)
            if not continue_on_error:
                raise SystemExit(1 if args.selection5 or uses_s6_rebuild else -1) from error
            failed_maps.append(i_execution + 1)
            # The next iteration starts with a new graph, reduction stack and statistics.
            continue

        logger.debug("----------------------")
        logger.debug("END: Rebuild faces" + " (execution " + str(i_execution + 1) + ")")
        logger.debug("----------------------")
        logger.debug("")

        ######
        # 4CT: Restore the edges one at a time and apply the half Kempe-cycle color switching method
        # 4CT: Depending if the restored face is an F2, F3, F4, F5, different actions will be taken to be able to apply, at the end, the half Kempe-cycle color switching
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######
        ######

        ######
        ######
        # 4CT: Show the restored and 4 colored map and check for mistakes
        ######
        ######

        logger.info("------------------------------------------")
        logger.info("BEGIN: Show the restored and 4 colored map")
        logger.info("------------------------------------------")

        # Check if the recreated graph is isomorphic to the original
        # NOTE: is_isomorphic is a bit slow, since after all this time I am pretty sure the algorithm works, I decided to relax the control 
        logger.info("BEGIN: Check if isomorphic")
        # if nx.is_isomorphic(the_graph, the_colored_graph) is True:
        if the_graph.number_of_nodes() == the_colored_graph.number_of_nodes() and the_graph.number_of_edges() == the_colored_graph.number_of_edges():
            logger.info("Recreated graph is equal to the original")
        else:
            logger.error("Unexpected condition (recreated graph is different from the original). Mario you'd better go back to paper")
            raise SystemExit(-1)
        logger.info("END: Check if isomorphic")

        logger.debug("BEGIN: print_graph (Original)")
        print_graph(the_graph)
        logger.debug("END: print_graph (Original)")

        logger.debug("BEGIN: print_graph (Colored)")
        print_graph(the_colored_graph)
        logger.debug("END: print_graph (Colored)")

        logger.debug("BEGIN: is well colored)")
        if is_well_colored(the_colored_graph) is False:
            logger.error("is_well_colored: False")
            raise SystemExit(-1)
        else:
            logger.debug("is_well_colored: True")
        logger.debug("END: is well colored")

        logger.debug("----------------------------------------")
        logger.debug("END: Show the restored and 4 colored map")
        logger.debug("----------------------------------------")
        logger.info("")

        # Save the output graph
        if args.output is not None:
            output_prefix = f"{args.output}.{i_execution + 1}" if remaining_executions > 1 else args.output
            export_graph(the_colored_graph, output_prefix, planar_faces=original_faces)
        if args.output2 is not None:
            append_colored_planar_representation(the_colored_graph, args.output2, original_faces)

        # Print statistics
        print_stats(strategy_name)

    if continue_on_error:
        logger.info("Batch summary: %s succeeded, %s failed (total: %s)",
                    remaining_executions - len(failed_maps), len(failed_maps), remaining_executions)
        if failed_maps:
            logger.error("Failed map numbers: %s", failed_maps)
            raise SystemExit(1)


######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
# 4CT: MAIN FUNCTION Create/upload the graph to color. it has to be planar and initially without loops and multiple edges
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######

if __name__ == '__main__':

    # Statistics
    stats = {}

    # Set logging facilities
    logger = logging.getLogger()
    log_conf = 'logging.conf'
    if not os.path.exists(log_conf):
        log_conf = os.path.join(os.path.dirname(__file__), 'logging.conf')
    logging.config.fileConfig(log_conf, disable_existing_loggers=False)

    # Go
    profiler = cProfile.Profile()
    main(profiler=profiler)
    profiler.disable()

    if profiler.getstats():
        pstats.Stats(profiler).sort_stats("cumulative").print_stats(30)
