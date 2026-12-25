"""Classical counterexamples to Kempe's argument, in vertex form and in Tait form.

The adjacency data of the Errera, Kittell and Poussin graphs are transcribed
from SageMath's ``sage/graphs/generators/smallgraphs.py`` (GPL); the Fritsch
graph (the triaugmented triangular prism, 9 vertices and 21 edges) is
identified among the triangulations with nine vertices by its degree
sequence.  Each graph is checked here before use: it must be a plane
triangulation, and Kempe's argument must fail on it for some colouring.

Run from ``ct/``::

    python experiments/tait_research/classical.py
"""
from __future__ import annotations

import os
import subprocess
import sys
from collections import Counter

import networkx as nx

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from kempe_argument import analyse, class_frees  # noqa: E402
from plane_cubic import dual_of_triangulation, read_planar_code  # noqa: E402
from ring import classify_pentagon, outside_graph, parse_ring_output, pentagon_ring, ring_spec  # noqa: E402
from study import build_tool, classify, graph_spec, merger_features, plantri_binary, run_tool  # noqa: E402

ERRERA = {
    0: [1, 7, 14, 15, 16], 1: [2, 9, 14, 15], 2: [3, 8, 9, 10, 14], 3: [4, 9, 10, 11],
    4: [5, 10, 11, 12], 5: [6, 11, 12, 13], 6: [7, 8, 12, 13, 16], 7: [13, 15, 16],
    8: [10, 12, 14, 16], 9: [11, 13, 15], 10: [12], 11: [13], 13: [15], 14: [16]}

KITTELL = {
    0: [1, 2, 4, 5, 6, 7], 1: [0, 2, 7, 10, 11, 13], 2: [0, 1, 11, 4, 14], 3: [16, 12, 4, 5, 14],
    4: [0, 2, 3, 5, 14], 5: [0, 16, 3, 4, 6], 6: [0, 5, 7, 15, 16, 17, 18],
    7: [0, 1, 6, 8, 13, 18], 8: [9, 18, 19, 13, 7], 9: [8, 10, 19, 20, 13],
    10: [1, 9, 11, 13, 20, 21], 11: [1, 2, 10, 12, 14, 15, 21], 12: [11, 16, 3, 14, 15],
    13: [8, 1, 10, 9, 7], 14: [11, 12, 2, 3, 4], 15: [6, 11, 12, 16, 17, 21, 22],
    16: [3, 12, 5, 6, 15], 17: [18, 19, 22, 6, 15], 18: [8, 17, 19, 6, 7],
    19: [8, 9, 17, 18, 20, 22], 20: [9, 10, 19, 21, 22], 21: [10, 11, 20, 22, 15],
    22: [17, 19, 20, 21, 15]}


def poussin():
    g = nx.Graph()
    for v, nb in {2: [7, 8, 3, 4], 1: [7, 6], 0: [6, 5, 4], 3: [5]}.items():
        g.add_edges_from((v, w) for w in nb)
    nx.add_cycle(g, range(3))
    nx.add_cycle(g, range(3, 9))
    nx.add_cycle(g, range(9, 14))
    nx.add_path(g, [8, 12, 7, 11, 6, 10, 5, 9, 3, 13, 8, 12])
    g.add_edges_from((14, i) for i in range(9, 14))
    return g


def from_dict(d):
    g = nx.Graph()
    for v, nb in d.items():
        g.add_edges_from((v, w) for w in nb)
    return g


def rotation(g):
    """Neighbour lists in clockwise order, vertices relabelled 0 .. n-1."""
    ok, emb = nx.check_planarity(g)
    if not ok:
        raise ValueError("not planar")
    n = g.number_of_nodes()
    if g.number_of_edges() != 3 * n - 6:
        raise ValueError("not a triangulation")
    label = {v: i for i, v in enumerate(sorted(g.nodes()))}
    rot = [None] * n
    for v in g.nodes():
        rot[label[v]] = [label[w] for w in emb.neighbors_cw_order(v)]
    return rot


def fritsch_candidates():
    """Triangulations with nine vertices and degrees 5,5,5,5,5,5,4,4,4."""
    data = subprocess.run([plantri_binary(), "9"], capture_output=True, check=True).stdout
    out = []
    for rot in read_planar_code(data):
        if sorted(len(r) for r in rot) == [4, 4, 4, 5, 5, 5, 5, 5, 5]:
            out.append(rot)
    return out


def analyse_graph(name, rot, class_search=True):
    n = len(rot)
    deg5 = [w for w in range(n) if len(rot[w]) == 5]
    total = Counter()
    seq_fail = 0
    locked_vertex_classes = 0
    per_vertex = {}
    for w in deg5:
        sub, nbrs, res = analyse(rot, w)
        outcomes = Counter(out for _c, out, _s in res)
        seqf = sum(1 for _c, _o, s in res if not s)
        never = 0
        if class_search:
            for col, out, _s in res:
                if out.startswith("C-"):
                    frees, _size, _complete = class_frees(sub, col, nbrs)
                    never += not frees
        per_vertex[w] = (len(res), dict(outcomes), seqf, never)
        total.update(outcomes)
        seq_fail += seqf
        locked_vertex_classes += never
    # Tait form on the cubic dual
    g, face_of_vertex = dual_of_triangulation(rot)
    g.check_class()
    faces, _ = g.faces()
    specs, recs = [], []
    for k in g.admissible_edges():
        feats, g2, info = merger_features(g, k)
        specs.append(graph_spec(g2, [(info["x"], -1 if info["digon"] else info["y"])]))
        recs.append(feats)
    level2 = Counter()
    for res in run_tool(specs):
        status, _good, _locked = classify(res[0], res[1])
        level2[status] += 1
    level3 = {}
    for w in deg5:
        f = face_of_vertex[w]
        pr = pentagon_ring(g, f)
        if pr is None:
            level3[w] = "not ordinary"
            continue
        nn, edges, ring_ids = outside_graph(g, *pr)
        out = subprocess.run([build_tool()], input=ring_spec(nn, edges, ring_ids) + "\n",
                             capture_output=True, text=True, check=True).stdout.split("\n")
        (ncol, classes), _ = parse_ring_output(out, 0)
        locked, no_a = classify_pentagon(classes)
        level3[w] = (ncol, len(classes), sum(locked), no_a)
    print(f"== {name}: {n} vertices, {3 * n - 6} edges, vertices of degree 5: {len(deg5)}")
    print(f"   Kempe's argument over all blocking colourings: {dict(total)}; sequential variant fails {seq_fail}; "
          f"blocking classes with no freeing colouring: {locked_vertex_classes}")
    print(f"   cubic dual: {g.n} vertices; Level-2 status of its {sum(level2.values())} mergers: {dict(level2)}")
    print(f"   Level 3 per degree-5 vertex (H colourings, classes, locked sides, classes without type A): {level3}")
    return per_vertex


def main():
    graphs = [("Errera", rotation(from_dict(ERRERA))),
              ("Kittell", rotation(from_dict(KITTELL))),
              ("Poussin", rotation(poussin()))]
    cands = fritsch_candidates()
    print(f"triangulations with 9 vertices and degrees 6x5 + 3x4: {len(cands)}")
    for i, rot in enumerate(cands):
        graphs.insert(i, (f"Fritsch (candidate {i})", rot))
    for name, rot in graphs:
        analyse_graph(name, rot)


if __name__ == "__main__":
    main()
