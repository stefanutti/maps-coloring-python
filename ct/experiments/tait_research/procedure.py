"""End-to-end runs: reduce to Theta with a structural rule, then recolour.

Reduction rules (they read only the map, never a colouring):

* every rule first merges across an admissible edge of a shortest face when a
  face has at most four sides (Lemmas 5 and 6 of the note: always undone with
  at most one switch);
* ``short``: otherwise the admissible edge whose two faces are shortest, then
  whose end faces are shortest;
* ``long``: otherwise a side of a shortest face whose other face is longest;
* ``diamond``: like ``short``, but the centre of a Birkhoff diamond first.

Ties are broken by edge number, so the order of the input matters.

Recolouring from Theta, at each step:

1. ``direct``: the colouring of the smaller graph is good; half switch;
2. ``local``: breadth-first search over switches of Kempe cycles through the
   two new edges (depth at most ``--local-depth``);
3. ``class``: breadth-first search over all Kempe switches of the smaller
   graph (at most ``--budget`` colourings);
4. ``ring``: at a pentagon, uncolour it and search the switches of the outside
   graph (paths may end on the pentagon) for a word that extends.

A step that no stage solves is a failure *within these budgets*: it does not
prove that its Kempe class has no good colouring.

Run from ``ct/``::

    python experiments/tait_research/procedure.py --family growth --sizes 100 200 --count 5
"""
from __future__ import annotations

import argparse
import os
import random
import sys
import time
from collections import Counter, deque

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from plane_cubic import from_faces, random_growth, theta  # noqa: E402
from ring import is_type_a  # noqa: E402
from tait import (PAIRS, extend, is_good, is_tait, kempe_cycle, kempe_cycles,  # noqa: E402
                  next_dart_of_colour, normalize, switch, transfer)


# ------------------------------------------------------------------ rules
def choose_edge(g, rule):
    faces, face_of = g.faces()
    lengths = [len(f) for f in faces]
    shortest = min(lengths)
    best = None
    for f, cyc in enumerate(faces):
        if lengths[f] != shortest and shortest <= 4:
            continue
        for d in cyc:
            k = d >> 1
            if not g.is_admissible(k):
                continue
            other = lengths[face_of[d ^ 1]]
            a, b = g.end_faces(k)
            ends = lengths[a] + lengths[b]
            if shortest <= 4 or rule == "short":
                key = (lengths[f], other, ends, k)
            elif rule == "long":
                key = (lengths[f], -other, ends, k)
            elif rule == "diamond":
                diamond = lengths[f] == other == lengths[a] == lengths[b] == 5
                key = (0 if diamond else 1, lengths[f], other, ends, k)
            else:
                raise ValueError(rule)
            if best is None or key < best[0]:
                best = (key, k)
    return best[1]


def reduce_to_theta(g, rule):
    steps = []
    while g.n > 2:
        k = choose_edge(g, rule)
        g2, info = g.merge(k)
        steps.append((g, k, info, g2))
        g = g2
    return steps


# --------------------------------------------------------------- searches
def cycles_through(g, col, edges):
    out = []
    seen = set()
    for e in edges:
        for a, b in PAIRS:
            if col[e] in (a, b):
                cyc = kempe_cycle(g, col, e, a, b)
                key = (a, b, min(cyc))
                if key not in seen:
                    seen.add(key)
                    out.append((a, b, cyc))
    return out


def local_search(g2, col, x, y, depth):
    start = tuple(col)
    seen = {normalize(g2, start)}
    frontier = [start]
    for level in range(1, depth + 1):
        nxt = []
        for cur in frontier:
            for a, b, cyc in cycles_through(g2, cur, (x, y)):
                if len(kempe_cycles(g2, cur, a, b)) < 2:
                    continue
                new = tuple(switch(cur, cyc, a, b))
                key = normalize(g2, new)
                if key in seen:
                    continue
                seen.add(key)
                if is_good(g2, new, x, y)[0]:
                    return new, level
                nxt.append(new)
        frontier = nxt
    return None, None


def class_search(g2, col, x, y, budget):
    start = tuple(col)
    seen = {normalize(g2, start)}
    queue = deque([(start, 0)])
    while queue:
        cur, dep = queue.popleft()
        for a, b in PAIRS:
            cycles = kempe_cycles(g2, cur, a, b)
            if len(cycles) < 2:
                continue
            for cyc in cycles:
                new = tuple(switch(cur, cyc, a, b))
                key = normalize(g2, new)
                if key in seen:
                    continue
                seen.add(key)
                if is_good(g2, new, x, y)[0]:
                    return new, dep + 1, len(seen)
                if len(seen) >= budget:
                    return None, None, len(seen)
                queue.append((new, dep + 1))
    return None, None, len(seen)


def pentagon_of(g, k):
    faces, face_of = g.faces()
    for d in (2 * k, 2 * k + 1):
        if len(faces[face_of[d]]) == 5:
            return faces[face_of[d]]
    return None


def ring_search(g, k, info, col2, budget):
    """Third procedure at a pentagon of the larger graph ``g``.

    The colouring of the outside graph H comes from the colouring ``col2`` of
    the smaller graph.  Search switches of H (cycles, or paths ending on the
    pentagon) for a ring word that extends; then colour the pentagon.
    """
    darts = pentagon_of(g, k)
    if darts is None:
        return None, None
    verts = [g.tail[d] for d in darts]
    vset = set(verts)
    sides = [d >> 1 for d in darts]
    ring = []
    for v in verts:
        out = [d >> 1 for d in g.rot[v] if (d >> 1) not in sides]
        if len(out) != 1:
            return None, None
        ring.append(out[0])
    if len(set(ring)) != 5 or any(set(g.ends(r)) <= vset for r in ring):
        return None, None
    base = transfer(g, info, col2)
    inner = set(sides)

    def components(col, a, b):
        seen = set()
        comps = []
        for e0 in range(g.m):
            if e0 in inner or e0 in seen or col[e0] not in (a, b):
                continue
            comp = [e0]
            seen.add(e0)
            stack = [e0]
            while stack:
                e = stack.pop()
                for w in g.ends(e):
                    if w in vset:
                        continue
                    for d in g.rot[w]:
                        f = d >> 1
                        if f not in seen and f not in inner and col[f] in (a, b):
                            seen.add(f)
                            comp.append(f)
                            stack.append(f)
            comps.append(comp)
        return comps

    def word(col):
        return "".join(str(col[r]) for r in ring)

    def finish(col):
        """Colour the five sides from a type A ring word.

        Side i joins vertex i and vertex i+1; at vertex i the two sides take
        the two colours other than the ring colour.  Fixing side 0 forces the
        others; keep the choice that closes up at vertex 0.
        """
        w = [col[r] for r in ring]
        for first in range(3):
            if first in (w[0], w[1]):
                continue
            side = [first]
            for i in range(1, 5):
                if side[-1] == w[i]:
                    break
                side.append(3 - side[-1] - w[i])
            if len(side) == 5 and len({side[4], side[0], w[0]}) == 3:
                out = list(col)
                for i in range(5):
                    out[sides[i]] = side[i]
                return out
        return None

    start = tuple(base)
    key0 = word(start)
    if is_type_a(key0):
        res = finish(list(start))
        return res, 0
    seen = {start}
    queue = deque([(start, 0)])
    while queue:
        cur, dep = queue.popleft()
        for a, b in PAIRS:
            comps = components(cur, a, b)
            if len(comps) < 2:
                continue
            for comp in comps:
                new = list(cur)
                for e in comp:
                    new[e] = a + b - new[e]
                new = tuple(new)
                if new in seen:
                    continue
                seen.add(new)
                if is_type_a(word(new)):
                    return finish(list(new)), dep + 1
                if len(seen) >= budget:
                    return None, None
                queue.append((new, dep + 1))
    return None, None


# ----------------------------------------------------------- reconstruction
def recolour(steps, local_depth, budget, ring_budget):
    g_last = steps[-1][3] if steps else theta()
    col = [0] * g_last.m
    for j, d in enumerate(g_last.rot[0]):
        col[d >> 1] = j
    stats = Counter()
    depths = Counter()
    failures = []
    for g, k, info, g2 in reversed(steps):
        x, y = info["x"], info["y"]
        stage = None
        if is_good(g2, col, x, y)[0]:
            stage = "direct"
        else:
            new, lev = local_search(g2, col, x, y, local_depth)
            if new is not None:
                col, stage = list(new), "local"
                depths[("local", lev)] += 1
            else:
                new, lev, _size = class_search(g2, col, x, y, budget)
                if new is not None:
                    col, stage = list(new), "class"
                    depths[("class", lev)] += 1
        if stage is not None:
            new_col = extend(g, k, info, col)
            assert new_col is not None
        else:
            new_col, lev = ring_search(g, k, info, col, ring_budget)
            if new_col is not None:
                stage = "ring"
                depths[("ring", lev)] += 1
            else:
                stage = "fail"
                faces, face_of = g.faces()
                failures.append((g.n, len(faces[face_of[2 * k]]), len(faces[face_of[2 * k + 1]])))
                return stats, depths, failures, False
        faces, face_of = g.faces()
        minf = min(len(faces[face_of[2 * k]]), len(faces[face_of[2 * k + 1]]))
        stats[(stage, "short" if minf <= 4 else "long")] += 1
        assert is_tait(g, new_col)
        col = new_col
    return stats, depths, failures, True


def generate(family, size, rng):
    if family == "growth":
        return random_growth(theta(), (size - 2) // 2, rng)
    if family == "growth5":
        from study import plantri_duals
        seed = plantri_duals(14, 5)[0]
        return random_growth(seed, max(0, (size - seed.n) // 2), rng, min_face=5)
    raise ValueError(family)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--family", choices=["growth", "growth5", "file"], default="growth")
    p.add_argument("--file", help="a .planar file (one map per line) for --family file")
    p.add_argument("--sizes", type=int, nargs="*", default=[100])
    p.add_argument("--count", type=int, default=5)
    p.add_argument("--rules", nargs="*", default=["short", "long", "diamond"])
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--local-depth", type=int, default=4)
    p.add_argument("--budget", type=int, default=400)
    p.add_argument("--ring-budget", type=int, default=4000)
    args = p.parse_args(argv)
    rng = random.Random(args.seed)
    jobs = []
    if args.family == "file":
        import json
        with open(args.file) as fh:
            for i, line in enumerate(fh):
                faces = json.loads(line)
                g, _ = from_faces([[e[:2] for e in f] for f in faces])
                jobs.append((f"{os.path.basename(args.file)}#{i}", g))
    else:
        for size in args.sizes:
            for i in range(args.count):
                jobs.append((f"{args.family}-{size}-{i}", generate(args.family, size, rng)))
    for name, g in jobs:
        g.check_class()
        for rule in args.rules:
            t0 = time.time()
            steps = reduce_to_theta(g, rule)
            stats, depths, failures, ok = recolour(steps, args.local_depth, args.budget, args.ring_budget)
            summary = {f"{s}/{t}": c for (s, t), c in sorted(stats.items())}
            print(f"{name} n={g.n} rule={rule} ok={ok} steps={len(steps)} {summary} "
                  f"depths={dict(sorted(depths.items()))} failures={failures} [{time.time() - t0:.1f}s]",
                  flush=True)


if __name__ == "__main__":
    main()
