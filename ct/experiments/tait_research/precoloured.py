"""Mergers compatible with a known colouring of a large map.

For a Tait colouring ``c`` of ``G`` and an admissible edge ``e = uv`` with
``c(e) = g``, call ``c`` *split at e* when ``u`` and ``v`` lie on one cycle of the
two colours other than ``g``.  Exactly then ``c`` is the half-switch extension
of a good colouring of ``G/e`` (Lemma 3 of the research note), so the merger
across ``e`` is undone directly by some colouring that leads back to ``c``.

This script measures, on the coloured maps that the main program writes, how
often a given colouring is split at an edge, by the lengths of the four faces
around the edge.  These are observations about one colouring per map, not
about its Kempe class.

Run from ``ct/``::

    python experiments/tait_research/precoloured.py maps_3000_maps_of_8000_faces.colored.planar --maps 5
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from plane_cubic import from_faces  # noqa: E402
from tait import is_tait  # noqa: E402

COLOUR = {"red": 0, "green": 1, "blue": 2}


def load(line):
    faces = json.loads(line)
    g, label_of = from_faces([[e[:2] for e in f] for f in faces])
    index = {v: k for k, v in label_of.items()}
    col = [-1] * g.m
    for f in faces:
        for a, b, name in f:
            ia, ib = index[a], index[b]
            for d in g.rot[ia]:
                if g.tail[d ^ 1] == ib:
                    col[d >> 1] = COLOUR[name]
    return g, col


def cycle_ids(g, col, a, b):
    """Component of every vertex in the 2-factor of colours a and b."""
    cid = [-1] * g.n
    count = 0
    for s in range(g.n):
        if cid[s] >= 0:
            continue
        v, prev = s, -1
        while cid[v] < 0:
            cid[v] = count
            nxt = None
            for d in g.rot[v]:
                if col[d >> 1] in (a, b) and (d >> 1) != prev:
                    nxt = d
                    break
            prev = nxt >> 1
            v = g.tail[nxt ^ 1]
        count += 1
    return cid, count


def analyse_map(g, col, table):
    faces, face_of = g.faces()
    ids = {}
    for a, b in ((0, 1), (0, 2), (1, 2)):
        ids[(a, b)] = cycle_ids(g, col, a, b)
    for k in g.admissible_edges():
        gam = col[k]
        a, b = sorted(x for x in range(3) if x != gam)
        cid, _ = ids[(a, b)]
        u, v = g.ends(k)
        split = cid[u] == cid[v]
        f1, f2 = sorted((len(faces[face_of[2 * k]]), len(faces[face_of[2 * k + 1]])))
        ea, eb = g.end_faces(k)
        e1, e2 = sorted((len(faces[ea]), len(faces[eb])))
        for key in (("all",), ("faces", min(f1, 9), min(f2, 9)),
                    ("config", min(f1, 9), min(f2, 9), min(e1, 9), min(e2, 9)),
                    ("merged_parity", (f1 + f2) % 2)):
            table[key][split] += 1
    return {p: ids[p][1] for p in ids}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("path")
    p.add_argument("--maps", type=int, default=5)
    args = p.parse_args(argv)
    table = defaultdict(Counter)
    with open(args.path) as fh:
        for i, line in enumerate(fh):
            if i >= args.maps:
                break
            g, col = load(line)
            g.check_class()
            assert is_tait(g, col), "the stored colouring is not a Tait colouring"
            cycles = analyse_map(g, col, table)
            print(f"map {i}: {g.n} vertices, {g.m} edges, cycles per two-factor {cycles}")
    def rate(key):
        c = table[key]
        tot = c[True] + c[False]
        return tot, (c[True] / tot if tot else float("nan"))
    tot, r = rate(("all",))
    print(f"all admissible edges: {tot}, split fraction {r:.3f}")
    print("by parity of the merged face:", {k[1]: "%d %.3f" % rate(k) for k in table if k[0] == "merged_parity"})
    print("by the two face lengths at the edge (count, split fraction):")
    for key in sorted(k for k in table if k[0] == "faces"):
        tot, r = rate(key)
        if tot >= 200:
            print(f"  {key[1:]}: {tot:6d}  {r:.3f}")
    print("most common four-face configurations (f1, f2, end1, end2):")
    common = sorted((k for k in table if k[0] == "config"), key=lambda k: -sum(table[k].values()))[:15]
    for key in common:
        tot, r = rate(key)
        print(f"  {key[1:]}: {tot:6d}  {r:.3f}")


if __name__ == "__main__":
    main()
