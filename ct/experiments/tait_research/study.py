"""Exhaustive Kempe-class study of single mergers on families of plane cubic graphs.

For every graph of a family and every admissible edge ``e`` it computes the
smaller graph ``G/e``, a few structural features of ``e``, and, with the C
program ``kempe_classes``, all Tait colourings of ``G/e`` (up to colour
names), their Kempe classes and the number of good colourings in each class.

A merger is

* ``direct``  when every colouring of ``G/e`` is good,
* ``kempe``   when every Kempe class of ``G/e`` contains a good colouring,
* ``locked``  when some Kempe class contains none,
* ``dead``    when no colouring of ``G/e`` is good.

Usage (from ``ct/``)::

    python experiments/tait_research/study.py all 4 11 --tag study_all
    python experiments/tait_research/study.py f5 12 19 --tag study_f5
    python experiments/tait_research/study.py growth 200 30 --seed 1 --tag study_rnd

Results go to ``debug/tait_research/<tag>.mergers.csv`` and
``<tag>.graphs.csv`` with a summary on standard output.
"""
from __future__ import annotations

import argparse
import csv
import os
import random
import subprocess
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from plane_cubic import (dual_of_triangulation, random_growth, read_planar_code,  # noqa: E402
                         theta)

CT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT_DIR = os.path.join(CT, "debug", "tait_research")
TOOL = os.path.join(OUT_DIR, "kempe_classes")
PLANTRI_SOURCE = os.path.join(CT, "plantri", "plantri55_modified", "plantri.c")


def build_tool():
    os.makedirs(OUT_DIR, exist_ok=True)
    src = os.path.join(HERE, "kempe_classes.c")
    if not os.path.exists(TOOL) or os.path.getmtime(TOOL) < os.path.getmtime(src):
        subprocess.run(["cc", "-O2", "-o", TOOL, src], check=True)
    return TOOL


def plantri_binary():
    path = os.environ.get("PLANTRI")
    if path:
        return path
    path = os.path.join(OUT_DIR, "plantri")
    if not os.path.exists(path):
        os.makedirs(OUT_DIR, exist_ok=True)
        subprocess.run(["cc", "-O3", "-o", path, PLANTRI_SOURCE], check=True)
    return path


def plantri_duals(n, min_degree=None):
    """Cubic duals of all plane triangulations with ``n`` vertices."""
    args = [plantri_binary()]
    if min_degree:
        args.append(f"-m{min_degree}")
    args.append(str(n))
    data = subprocess.run(args, capture_output=True, check=True).stdout
    return [dual_of_triangulation(adj)[0] for adj in read_planar_code(data)]


def graph_spec(g, pairs):
    lines = [f"{g.n} {g.m} {len(pairs)}"]
    lines += [f"{a} {b}" for a, b in (g.ends(j) for j in range(g.m))]
    lines += [f"{x} {y}" for x, y in pairs]
    return "\n".join(lines)


def run_tool(specs):
    """Run ``kempe_classes`` on a list of graph specs; return per-graph class lists."""
    if not specs:
        return []
    out = subprocess.run([build_tool()], input="\n".join(specs) + "\n",
                         capture_output=True, text=True, check=True).stdout.split("\n")
    results, pos = [], 0
    for _ in specs:
        head = out[pos].split()
        pos += 1
        if head[0] == "OVERFLOW":
            results.append(None)
            continue
        ncol, ncls = int(head[0]), int(head[1])
        classes = []
        for _ in range(ncls):
            vals = list(map(int, out[pos].split()))
            pos += 1
            classes.append((vals[0], vals[1:]))
        results.append((ncol, classes))
    return results


def odd_distance(g2, mface):
    faces, _ = g2.faces()
    dist = g2.dual_distances(mface)
    best = None
    for f, cyc in enumerate(faces):
        if f != mface and len(cyc) % 2 == 1 and dist[f] >= 0:
            best = dist[f] if best is None else min(best, dist[f])
    return -1 if best is None else best


def merger_features(g, k):
    faces, face_of = g.faces()
    f1, f2 = sorted((len(faces[face_of[2 * k]]), len(faces[face_of[2 * k + 1]])))
    a, b = g.end_faces(k)
    la, lb = sorted((len(faces[a]), len(faces[b])))
    g2, info = g.merge(k)
    x, y = info["x"], info["y"]
    faces2, face_of2 = g2.faces()
    mface = face_of2[2 * x] if face_of2[2 * x] in (face_of2[2 * y], face_of2[2 * y + 1]) \
        else face_of2[2 * x + 1]
    kappa = None if info["digon"] else g2.kappa(x, y)
    odd_g = sum(1 for c in faces if len(c) % 2)
    feats = {
        "n": g.n, "f1": f1, "f2": f2, "end1": la, "end2": lb,
        "merged": f1 + f2 - 4 if not info["digon"] else max(f1, f2) - 2,
        "digon": int(info["digon"]),
        "kappa": -1 if kappa is None else kappa,
        "diamond": int(f1 == f2 == la == lb == 5),
        "odd_faces": odd_g,
        "odd_among4": sum(1 for L in (f1, f2, la, lb) if L % 2),
        "odd_dist": odd_distance(g2, mface),
        "min_face_g": min(len(c) for c in faces),
    }
    return feats, g2, info


def locked_sizes(classes):
    return sorted(c[0] for c in classes if c[1][0] == 0)


def classify(ncol, classes):
    good = sum(c[1][0] for c in classes)
    locked = sum(1 for c in classes if c[1][0] == 0)
    if ncol == 0:
        return "nocolouring", good, locked
    if good == ncol:
        status = "direct"
    elif locked == 0:
        status = "kempe"
    elif good == 0:
        status = "dead"
    else:
        status = "locked"
    return status, good, locked


def study_graphs(graphs, tag, graph_kempe=True, verbose=True):
    os.makedirs(OUT_DIR, exist_ok=True)
    mpath = os.path.join(OUT_DIR, f"{tag}.mergers.csv")
    gpath = os.path.join(OUT_DIR, f"{tag}.graphs.csv")
    mfields = ["graph", "edge", "n", "f1", "f2", "end1", "end2", "merged", "digon", "kappa",
               "diamond", "odd_faces", "odd_among4", "odd_dist", "min_face_g",
               "colourings", "classes", "good", "locked_classes", "status",
               "min_class_good_fraction", "locked_sizes"]
    gfields = ["graph", "n", "faces_hist", "colourings_g", "classes_g", "mergers",
               "direct", "kempe", "locked", "dead", "best"]
    totals = Counter()
    graphs_without_kempe_merger = []
    with open(mpath, "w", newline="") as mf, open(gpath, "w", newline="") as gf:
        mw = csv.DictWriter(mf, fieldnames=mfields)
        gw = csv.DictWriter(gf, fieldnames=gfields)
        mw.writeheader()
        gw.writeheader()
        for gi, g in enumerate(graphs):
            g.check_class()
            records, specs = [], []
            for k in g.admissible_edges():
                feats, g2, info = merger_features(g, k)
                pair = (info["x"], -1 if info["digon"] else info["y"])
                records.append((k, feats))
                specs.append(graph_spec(g2, [pair]))
            if graph_kempe:
                specs.append(graph_spec(g, []))
            results = run_tool(specs)
            own = results[-1] if graph_kempe else None
            counts = Counter()
            for (k, feats), res in zip(records, results):
                if res is None:
                    status, good, locked, ncol, ncls, frac = "overflow", -1, -1, -1, -1, -1
                    lsizes = []
                else:
                    ncol, classes = res
                    ncls = len(classes)
                    status, good, locked = classify(ncol, classes)
                    frac = min((c[1][0] / c[0]) for c in classes) if classes else 0
                    lsizes = locked_sizes(classes)
                counts[status] += 1
                row = {"graph": gi, "edge": k, **feats, "colourings": ncol, "classes": ncls,
                       "good": good, "locked_classes": locked, "status": status,
                       "min_class_good_fraction": round(frac, 4),
                       "locked_sizes": " ".join(map(str, lsizes))}
                mw.writerow(row)
            totals.update(counts)
            best = ("direct" if counts["direct"] else "kempe" if counts["kempe"]
                    else "locked" if counts["locked"] else "dead")
            if best in ("locked", "dead"):
                graphs_without_kempe_merger.append(gi)
            hist = Counter(g.face_lengths())
            gw.writerow({"graph": gi, "n": g.n,
                         "faces_hist": " ".join(f"{L}:{c}" for L, c in sorted(hist.items())),
                         "colourings_g": own[0] if own else "",
                         "classes_g": len(own[1]) if own else "",
                         "mergers": sum(counts.values()), "direct": counts["direct"],
                         "kempe": counts["kempe"], "locked": counts["locked"],
                         "dead": counts["dead"], "best": best})
            if verbose and (gi + 1) % 500 == 0:
                print(f"  {tag}: {gi + 1} graphs", file=sys.stderr)
    summary = {"tag": tag, "graphs": len(graphs), "mergers": sum(totals.values()),
               **{s: totals[s] for s in ("direct", "kempe", "locked", "dead", "overflow")},
               "graphs_without_kempe_merger": graphs_without_kempe_merger}
    return summary


def study_pentagons(graphs, tag, verbose=True):
    """Third procedure on every ordinary pentagon: uncolour it, switch outside.

    For each pentagon and each of its five sides, counts the Kempe classes of
    the outside graph ``H`` that a colouring of the merged graph reaches and
    that contain no word extending into the pentagon.
    """
    from ring import (classify_pentagon, outside_graph, parse_ring_output,  # noqa: E402
                      pentagon_ring, ring_spec)
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, f"{tag}.pentagons.csv")
    fields = ["graph", "n", "face", "side", "edge", "other_face", "end1", "end2",
              "h_colourings", "h_classes", "locked_classes", "classes_without_type_a"]
    totals = Counter()
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for gi, g in enumerate(graphs):
            faces, face_of = g.faces()
            jobs = []
            for f, cyc in enumerate(faces):
                if len(cyc) != 5:
                    continue
                pr = pentagon_ring(g, f)
                if pr is None:
                    totals["not_ordinary"] += 1
                    continue
                n, edges, ring_ids = outside_graph(g, *pr)
                jobs.append((f, cyc, ring_spec(n, edges, ring_ids)))
            if not jobs:
                continue
            out = subprocess.run([build_tool()], input="\n".join(j[2] for j in jobs) + "\n",
                                 capture_output=True, text=True, check=True).stdout.split("\n")
            pos = 0
            for f, cyc, _spec in jobs:
                res, pos = parse_ring_output(out, pos)
                if res is None:
                    totals["overflow"] += 1
                    continue
                ncol, classes = res
                locked, no_a = classify_pentagon(classes)
                for i in range(5):
                    k = cyc[i] >> 1
                    other = face_of[cyc[i] ^ 1]
                    a, b = g.end_faces(k)
                    la, lb = sorted((len(faces[a]), len(faces[b])))
                    w.writerow({"graph": gi, "n": g.n, "face": f, "side": i, "edge": k,
                                "other_face": len(faces[other]), "end1": la, "end2": lb,
                                "h_colourings": ncol, "h_classes": len(classes),
                                "locked_classes": locked[i], "classes_without_type_a": no_a})
                    totals["sides"] += 1
                    totals["locked_sides"] += locked[i] > 0
                totals["pentagons"] += 1
                totals["pentagons_with_class_without_type_a"] += no_a > 0
            if verbose and (gi + 1) % 50 == 0:
                print(f"  {tag}: {gi + 1} graphs", file=sys.stderr)
    return {"tag": tag, "graphs": len(graphs), **totals}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="family", required=True)
    a = sub.add_parser("all", help="duals of all triangulations with n1..n2 vertices")
    a.add_argument("n1", type=int)
    a.add_argument("n2", type=int)
    f = sub.add_parser("f5", help="duals of triangulations with minimum degree 5")
    f.add_argument("n1", type=int)
    f.add_argument("n2", type=int)
    r = sub.add_parser("growth", help="random growth from Theta")
    r.add_argument("count", type=int)
    r.add_argument("steps", type=int)
    r.add_argument("--seed", type=int, default=1)
    r.add_argument("--min-face", type=int, default=None,
                   help="keep every face at least this long (start from the 24-vertex fullerene)")
    r.add_argument("--min-steps", type=int, default=1)
    for s in (a, f, r):
        s.add_argument("--tag", required=True)
        s.add_argument("--pentagons", action="store_true",
                       help="also run the third procedure on every ordinary pentagon")
    args = p.parse_args(argv)
    if args.family == "all":
        graphs = [g for n in range(args.n1, args.n2 + 1) for g in plantri_duals(n)]
    elif args.family == "f5":
        graphs = [g for n in range(args.n1, args.n2 + 1) for g in plantri_duals(n, 5)]
    else:
        rng = random.Random(args.seed)
        if args.min_face:
            seed = plantri_duals(14, 5)[0]
            graphs = [random_growth(seed, rng.randint(args.min_steps, args.steps), rng,
                                    min_face=args.min_face) for _ in range(args.count)]
        else:
            graphs = [random_growth(theta(), rng.randint(args.min_steps, args.steps), rng)
                      for _ in range(args.count)]
    summary = study_graphs(graphs, args.tag)
    print(summary)
    if args.pentagons:
        print(study_pentagons(graphs, args.tag))


if __name__ == "__main__":
    main()
