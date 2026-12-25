"""Tait colourings, Kempe cycles and the inverse of a merger.

A Tait colouring is a list ``col`` with ``col[k]`` in ``{0, 1, 2}`` for every
edge ``k``, the three edges at each vertex having distinct colours.  Colourings
are compared up to the names of the colours through ``normalize``: the darts of
vertex 0, in rotation order, get colours 0, 1, 2.

Terminology of the research note:

* the ``(a, b)``-cycles of a colouring are the components of the subgraph of
  the edges coloured ``a`` or ``b``; switching one exchanges ``a`` and ``b`` on
  it (a Kempe switch);
* after the merger across edge ``k``, the smaller graph has two new edges
  ``x`` and ``y`` (or one, ``x == y``, when ``k`` lies on a digon);
* a colouring of the smaller graph is *good* when ``x`` and ``y`` lie on a
  common Kempe cycle whose two colours include both of theirs.  Exactly then
  the half switch of ``extend`` produces a colouring of the larger graph.
"""
from __future__ import annotations

from collections import deque
from itertools import permutations

PAIRS = ((0, 1), (0, 2), (1, 2))


def is_tait(g, col):
    for v in range(g.n):
        if len({col[d >> 1] for d in g.rot[v]}) != 3:
            return False
    return all(c in (0, 1, 2) for c in col)


def normalize(g, col):
    perm = [0, 0, 0]
    for j, d in enumerate(g.rot[0]):
        perm[col[d >> 1]] = j
    return tuple(perm[c] for c in col)


def bfs_vertex_order(g):
    seen = [False] * g.n
    order = []
    queue = deque([0])
    seen[0] = True
    while queue:
        v = queue.popleft()
        order.append(v)
        for d in g.rot[v]:
            w = g.tail[d ^ 1]
            if not seen[w]:
                seen[w] = True
                queue.append(w)
    return order


def enumerate_tait(g, limit=None):
    """All Tait colourings of ``g`` up to colour names (normalized), as tuples."""
    ends = [g.ends(k) for k in range(g.m)]
    inc = [[d >> 1 for d in g.rot[v]] for v in range(g.n)]
    order = bfs_vertex_order(g)
    col = [-1] * g.m
    used = [0] * g.n
    out = []

    def put(k, c):
        col[k] = c
        a, b = ends[k]
        used[a] |= 1 << c
        used[b] |= 1 << c

    def take(k, c):
        col[k] = -1
        a, b = ends[k]
        used[a] &= ~(1 << c)
        used[b] &= ~(1 << c)

    for j, k in enumerate(inc[0]):
        a, b = ends[k]
        other = b if a == 0 else a
        if used[other] >> j & 1:
            return out
        put(k, j)

    def rec(i):
        if limit is not None and len(out) >= limit:
            return
        if i == len(order):
            out.append(tuple(col))
            return
        v = order[i]
        unc = [k for k in inc[v] if col[k] < 0]
        if not unc:
            rec(i + 1)
            return
        missing = [c for c in range(3) if not used[v] >> c & 1]
        if len(missing) != len(unc):
            return
        for perm in permutations(missing):
            done = []
            ok = True
            for k, c in zip(unc, perm):
                a, b = ends[k]
                w = b if a == v else a
                if used[w] >> c & 1:
                    ok = False
                    break
                put(k, c)
                done.append((k, c))
            if ok:
                rec(i + 1)
            for k, c in reversed(done):
                take(k, c)

    rec(1)
    return out


def next_dart_of_colour(g, col, vertex, colour):
    for z in g.rot[vertex]:
        if col[z >> 1] == colour:
            return z
    raise AssertionError("colour missing at a vertex: not a Tait colouring")


def kempe_cycle(g, col, k, a, b):
    """Edges, in order, of the ``(a, b)``-cycle through edge ``k``."""
    c = col[k]
    if c not in (a, b):
        raise ValueError("edge colour is not in the pair")
    cyc = [k]
    d = 2 * k
    while True:
        h = g.tail[d ^ 1]
        c = a + b - c
        nd = next_dart_of_colour(g, col, h, c)
        if nd >> 1 == k:
            return cyc
        cyc.append(nd >> 1)
        d = nd


def kempe_cycles(g, col, a, b):
    seen = [False] * g.m
    cycles = []
    for k in range(g.m):
        if not seen[k] and col[k] in (a, b):
            cyc = kempe_cycle(g, col, k, a, b)
            for e in cyc:
                seen[e] = True
            cycles.append(cyc)
    return cycles


def switch(col, cycle, a, b):
    new = list(col)
    for e in cycle:
        new[e] = a + b - new[e]
    return new


def is_good(g2, col, x, y):
    """Whether ``x`` and ``y`` share a Kempe cycle of a pair containing both colours.

    Returns ``(good, beta)``; ``beta`` is the second colour of a suitable pair.
    """
    if x == y:
        return True, None
    cx, cy = col[x], col[y]
    if cx != cy:
        return y in kempe_cycle(g2, col, x, cx, cy), cy
    for beta in range(3):
        if beta != cx and y in kempe_cycle(g2, col, x, cx, beta):
            return True, beta
    return False, None


def transfer(g, info, col2):
    """Colours of the larger graph's edges, copied from the chains of the smaller one."""
    col = [-1] * g.m
    for j, chain in enumerate(info["chain"]):
        for old in chain:
            col[old] = col2[j]
    return col


def extend(g, k, info, col2):
    """Half switch: a Tait colouring of ``g`` from a good colouring of ``g.merge(k)``.

    Copy the colours to ``g - k``; both ends of ``k`` then see a repeated colour.
    Follow the alternating path from one end; when it reaches the other end,
    exchange its two colours and give ``k`` the colour that both ends miss.
    Returns ``None`` when no alternating path joins the two ends.
    """
    col = transfer(g, info, col2)
    u, v = g.ends(k)
    du = [d for d in g.rot[u] if d >> 1 != k]
    dv = [d for d in g.rot[v] if d >> 1 != k]
    c0 = col[du[0] >> 1]
    cy = col[dv[0] >> 1]
    assert col[du[1] >> 1] == c0 and col[dv[1] >> 1] == cy
    betas = [cy] if cy != c0 else [b for b in range(3) if b != c0]
    for beta in betas:
        for start in du:
            path = []
            d, c = start, c0
            while True:
                path.append(d >> 1)
                h = g.tail[d ^ 1]
                if h == v:
                    new = list(col)
                    for e in path:
                        new[e] = c0 + beta - new[e]
                    new[k] = 3 - c0 - beta
                    return new
                if h == u:
                    break
                c = c0 + beta - c
                d = next_dart_of_colour(g, col, h, c)
    return None


def kempe_neighbours(g, col):
    """Normalized colourings one Kempe switch away (switching a lone cycle only renames)."""
    for a, b in PAIRS:
        cycles = kempe_cycles(g, col, a, b)
        if len(cycles) < 2:
            continue
        for cyc in cycles:
            yield normalize(g, switch(col, cyc, a, b))


def kempe_class(g, col, limit=None):
    start = normalize(g, col)
    seen = {start}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        for nxt in kempe_neighbours(g, cur):
            if nxt not in seen:
                seen.add(nxt)
                if limit is not None and len(seen) >= limit:
                    return seen, False
                queue.append(nxt)
    return seen, True


def search_good(g2, col, x, y, budget):
    """Breadth-first search of the Kempe class for a good colouring.

    Returns ``(colouring, switches, states, exhausted)``.  ``colouring`` is
    ``None`` when none was found; ``exhausted`` tells whether the whole class
    was visited (then no good colouring exists in it).
    """
    start = normalize(g2, col)
    if is_good(g2, start, x, y)[0]:
        return start, 0, 1, False
    depth = {start: 0}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        for nxt in kempe_neighbours(g2, cur):
            if nxt in depth:
                continue
            depth[nxt] = depth[cur] + 1
            if is_good(g2, nxt, x, y)[0]:
                return nxt, depth[nxt], len(depth), False
            if len(depth) >= budget:
                return None, None, len(depth), False
            queue.append(nxt)
    return None, None, len(depth), True


def classify_merger(g, k):
    """Exhaustive classification of the merger across ``k`` (small graphs only).

    Returns a dict with the number of colourings of the smaller graph (up to
    names), of Kempe classes, of good colourings, and of classes without a
    good colouring.
    """
    g2, info = g.merge(k)
    x, y = info["x"], info["y"]
    cols = enumerate_tait(g2)
    index = {c: i for i, c in enumerate(cols)}
    parent = list(range(len(cols)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, c in enumerate(cols):
        for nxt in kempe_neighbours(g2, c):
            a, b = find(i), find(index[nxt])
            if a != b:
                parent[a] = b
    good = [is_good(g2, c, x, y)[0] for c in cols]
    classes = {}
    for i in range(len(cols)):
        r = find(i)
        size, ngood = classes.get(r, (0, 0))
        classes[r] = (size + 1, ngood + good[i])
    locked = sum(1 for size, ng in classes.values() if ng == 0)
    return {"colourings": len(cols), "classes": len(classes), "good": sum(good),
            "locked_classes": locked,
            "class_sizes": sorted(s for s, _ in classes.values()),
            "x": x, "y": y, "digon": info["digon"]}
