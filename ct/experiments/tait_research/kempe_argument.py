"""Kempe's 1879 argument for a vertex of degree five, and Heawood's objection.

Setting: a plane triangulation ``T``, a vertex ``w`` of degree five with
neighbours ``n0 .. n4`` in cyclic order, and a proper 4-colouring of ``T - w``
in which the neighbours use all four colours.  Then exactly one colour is
repeated, on two neighbours at distance two.  Name the neighbours
``p1 .. p5`` starting from the one between the two repeated vertices, so that
the colours are ``a b c d b``.

Kempe's argument:

A. if ``p1`` and ``p3`` lie in different ``(a, c)``-chains, switch the chain of
   ``p1``: colour ``a`` is freed;
B. if ``p1`` and ``p4`` lie in different ``(a, d)``-chains, switch the chain of
   ``p1``: colour ``a`` is freed;
C. otherwise switch, at the same time, the ``(b, d)``-chain of ``p2`` and the
   ``(b, c)``-chain of ``p5``.  Kempe claimed that this frees ``b``.

Heawood (1890) showed that the two chains of step C can meet, so that the
simultaneous switch is not a colouring.  ``sequential`` is the variant that
switches the first chain and then recomputes the second.

``class_frees`` searches the whole Kempe class of the colouring (all chain
switches, any number) for a colouring in which the neighbours use at most
three colours.  This is the vertex form of the third procedure of the note.
"""
from __future__ import annotations

from collections import deque


def components(adj, col, vertices, a, b):
    """Kempe chains: components of the subgraph on vertices coloured a or b."""
    comp = {}
    for s in vertices:
        if s in comp or col[s] not in (a, b):
            continue
        comp[s] = s
        stack = [s]
        while stack:
            v = stack.pop()
            for t in adj[v]:
                if t in col and t not in comp and col[t] in (a, b):
                    comp[t] = s
                    stack.append(t)
    return comp


def chain(adj, col, start, a, b):
    out = {start}
    stack = [start]
    while stack:
        v = stack.pop()
        for t in adj[v]:
            if t in col and t not in out and col[t] in (a, b):
                out.add(t)
                stack.append(t)
    return out


def swap(col, verts, a, b):
    new = dict(col)
    for v in verts:
        new[v] = a + b - new[v] if new[v] in (a, b) else new[v]
    return new


def proper(adj, col):
    return all(col[v] != col[t] for v in col for t in adj[v] if t in col)


def label_neighbours(nbrs, col):
    """Rotate the neighbours so that their colours read a b c d b; None if impossible."""
    cs = [col[v] for v in nbrs]
    if len(set(cs)) != 4:
        return None
    for r in range(5):
        if cs[r] == cs[(r + 2) % 5]:
            mid = (r + 1) % 5
            p = [nbrs[(mid + i) % 5] for i in range(5)]
            return p
    return None


def kempe_argument(adj, col, nbrs):
    """Outcome of Kempe's argument: 'A', 'B', 'C', 'C-overlap' or 'C-clash'.

    'C' means that the simultaneous switch of step C gives a colouring that
    frees a colour.  'C-overlap': the two chains share a vertex.  'C-clash':
    they are disjoint but adjacent vertices end with the same colour.
    """
    p = label_neighbours(nbrs, col)
    if p is None:
        raise ValueError("neighbours do not use four colours")
    a, b, c, d = col[p[0]], col[p[1]], col[p[2]], col[p[3]]
    if p[2] not in chain(adj, col, p[0], a, c):
        return "A"
    if p[3] not in chain(adj, col, p[0], a, d):
        return "B"
    dch = chain(adj, col, p[1], b, d)
    cch = chain(adj, col, p[4], b, c)
    if dch & cch:
        return "C-overlap"
    new = dict(col)
    for v in dch:
        new[v] = b + d - new[v]
    for v in cch:
        new[v] = b + c - new[v]
    if not proper(adj, new):
        return "C-clash"
    if len({new[v] for v in nbrs}) > 3:
        raise AssertionError("step C gave a colouring but did not free a colour")
    return "C"


def sequential(adj, col, nbrs):
    """Kempe's step C done one chain at a time: True if a colour is freed."""
    p = label_neighbours(nbrs, col)
    a, b, c, d = col[p[0]], col[p[1]], col[p[2]], col[p[3]]
    if p[2] not in chain(adj, col, p[0], a, c) or p[3] not in chain(adj, col, p[0], a, d):
        return True
    col1 = swap(col, chain(adj, col, p[1], b, d), b, d)
    if len({col1[v] for v in nbrs}) < 4:
        return True
    if p[2] not in chain(adj, col1, p[4], b, c):
        col2 = swap(col1, chain(adj, col1, p[4], b, c), b, c)
        return len({col2[v] for v in nbrs}) < 4
    return False


def canonical(col, order):
    mp = {}
    out = []
    for v in order:
        x = col[v]
        if x not in mp:
            mp[x] = len(mp)
        out.append(mp[x])
    return tuple(out)


def class_frees(adj, col, nbrs, limit=200000):
    """Search the Kempe class of ``col`` (on T - w) for a colouring freeing a colour.

    Returns ``(frees, size, complete)``.
    """
    order = sorted(col)
    start = canonical(col, order)
    seen = {start}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        cc = dict(zip(order, cur))
        if len({cc[v] for v in nbrs}) < 4:
            return True, len(seen), False
        for a in range(4):
            for b in range(a + 1, 4):
                comps = components(adj, cc, order, a, b)
                roots = set(comps.values())
                if len(roots) < 2:
                    continue
                for r in roots:
                    new = swap(cc, [v for v, s in comps.items() if s == r], a, b)
                    key = canonical(new, order)
                    if key not in seen:
                        seen.add(key)
                        if len(seen) > limit:
                            return False, len(seen), False
                        queue.append(key)
    return False, len(seen), True


def four_colourings(adj, vertices):
    """All proper 4-colourings of the induced graph, up to colour names."""
    order = sorted(vertices, key=lambda v: -len(adj[v]))
    col = {}
    out = []

    def rec(i, used):
        if i == len(order):
            out.append(dict(col))
            return
        v = order[i]
        for c in range(min(4, used + 1)):
            if all(col.get(t) != c for t in adj[v]):
                col[v] = c
                rec(i + 1, max(used, c + 1))
                del col[v]

    rec(0, 0)
    return out


def triangulation_from_rotation(rot):
    adj = {v: list(nbrs) for v, nbrs in enumerate(rot)}
    return adj


def analyse(rot, w):
    """All colourings of T - w that block w, with the outcome of each variant."""
    adj = triangulation_from_rotation(rot)
    nbrs = adj[w]
    if len(nbrs) != 5:
        raise ValueError("vertex does not have degree five")
    sub = {v: [t for t in adj[v] if t != w] for v in adj if v != w}
    results = []
    for col in four_colourings(sub, list(sub)):
        if len({col[v] for v in nbrs}) != 4:
            continue
        out = kempe_argument(sub, col, nbrs)
        seq = sequential(sub, col, nbrs)
        results.append((col, out, seq))
    return sub, nbrs, results
