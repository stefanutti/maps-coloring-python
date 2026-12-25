"""Pentagon rings: Kempe classes of the map outside a pentagon.

For a pentagon ``F = v1 ... v5`` with outgoing edges ``g1 ... g5`` (``gi`` at
``vi``), let ``H`` be the graph left after removing the five vertices of ``F``;
each ``gi`` keeps its outer end and gets a free end.  A colouring of ``H`` is
proper at every vertex of ``H`` and says nothing at the free ends.  Its
*ring word* is the sequence of colours of ``g1 ... g5``.  By parity one colour
occurs three times and the other two once (the *singletons*).

* The word extends into ``F`` iff the two singletons are adjacent (type A).
* After the merger across ``vi v(i+1)``, a colouring of the smaller graph is a
  colouring of ``H`` whose word is compatible with the path that replaces
  ``F``; relative to ``i`` the singletons sit at offsets ``{0,1}``,
  ``{0,2}``, ``{2,4}`` or ``{1,4}``.

Switches in ``H`` exchange two colours on a two-coloured cycle of ``H`` or on a
two-coloured path between two free ends.  These are the moves of the third
procedure of the research note: uncolour the pentagon, switch outside, colour
the pentagon again.
"""
from __future__ import annotations

from itertools import permutations

TS_OFFSETS = ({0, 1}, {0, 2}, {2, 4}, {1, 4})


def singletons(word):
    counts = {c: word.count(c) for c in set(word)}
    return frozenset(i for i, c in enumerate(word) if counts[c] == 1)


def is_type_a(word):
    s = sorted(singletons(word))
    if len(s) != 2:
        return False
    a, b = s
    return (b - a) % 5 in (1, 4)


def ts_compatible(word, i):
    """Whether the ring word comes from a colouring of the graph merged across side i."""
    s = singletons(word)
    if len(s) != 2:
        return False
    rel = {(p - i) % 5 for p in s}
    return rel in TS_OFFSETS


def pentagon_ring(g, f):
    """Data of the pentagon ``f`` of ``g`` (a face index).

    Returns ``(vertices, ring_edges)`` with the five vertices in face order and
    the outgoing edge at each, or ``None`` when the pentagon is not ordinary
    (an outgoing edge has both ends on the pentagon, or two coincide).
    """
    faces, _ = g.faces()
    darts = faces[f]
    if len(darts) != 5:
        raise ValueError("not a pentagon")
    verts = [g.tail[d] for d in darts]
    on_face = {d >> 1 for d in darts}
    ring = []
    for v in verts:
        out = [d >> 1 for d in g.rot[v] if (d >> 1) not in on_face]
        if len(out) != 1:
            return None
        ring.append(out[0])
    vs = set(verts)
    for k in ring:
        a, b = g.ends(k)
        if a in vs and b in vs:
            return None
    if len(set(ring)) != 5:
        return None
    return verts, ring


def outside_graph(g, verts, ring):
    """Edge list of ``H`` with five free ends, vertex 0 an ordinary vertex.

    Returns ``(n, edges, ring_ids)`` in the input format of ``kempe_classes``.
    """
    vs = set(verts)
    keep = [w for w in range(g.n) if w not in vs]
    index = {w: i for i, w in enumerate(keep)}
    edges, ring_ids = [], []
    free = len(keep)
    pos = {k: i for i, k in enumerate(ring)}
    ring_ids = [None] * 5
    for k in range(g.m):
        a, b = g.ends(k)
        if a in vs and b in vs:
            continue
        if k in pos:
            outer = b if a in vs else a
            ring_ids[pos[k]] = len(edges)
            edges.append((index[outer], free))
            free += 1
        else:
            edges.append((index[a], index[b]))
    return free, edges, ring_ids


def ring_spec(n, edges, ring_ids):
    lines = [f"{n} {len(edges)} -{len(ring_ids)}"]
    lines += [f"{a} {b}" for a, b in edges]
    lines.append(" ".join(map(str, ring_ids)))
    return "\n".join(lines)


def parse_ring_output(lines, pos):
    """Parse one graph of ``kempe_classes`` ring output starting at ``lines[pos]``."""
    head = lines[pos].split()
    pos += 1
    if head[0] == "OVERFLOW":
        return None, pos
    ncls = int(head[1])
    classes = []
    for _ in range(ncls):
        parts = lines[pos].split()
        pos += 1
        size, nw = int(parts[0]), int(parts[1])
        classes.append((size, parts[2:2 + nw]))
    return (int(head[0]), classes), pos


def classify_pentagon(classes):
    """Per side ``i`` of the pentagon: number of classes that a merged colouring
    reaches and that contain no type A word (locked under the third procedure)."""
    locked = []
    for i in range(5):
        bad = 0
        for _size, words in classes:
            relevant = any(ts_compatible(w, i) for w in words)
            free = any(is_type_a(w) for w in words)
            if relevant and not free:
                bad += 1
        locked.append(bad)
    no_type_a = sum(1 for _s, words in classes if not any(is_type_a(w) for w in words))
    return locked, no_type_a


# ----------------------------------------------------------- slow reference
def python_ring_classes(n, edges, ring_ids):
    """Reference implementation of the ring mode (small graphs only)."""
    inc = [[] for _ in range(n)]
    for k, (a, b) in enumerate(edges):
        inc[a].append(k)
        inc[b].append(k)
    deg = [len(x) for x in inc]
    m = len(edges)
    order = list(range(n))
    col = [-1] * m
    out = []

    def ok_vertex(v):
        cs = [col[k] for k in inc[v] if col[k] >= 0]
        return len(cs) == len(set(cs))

    def rec(i):
        if i == m:
            out.append(tuple(col))
            return
        for c in range(3):
            col[i] = c
            a, b = edges[i]
            if (deg[a] == 1 or ok_vertex(a)) and (deg[b] == 1 or ok_vertex(b)):
                rec(i + 1)
            col[i] = -1

    # fix vertex 0
    rec(0)
    del order

    def norm(c):
        perm = [0, 0, 0]
        for j, k in enumerate(inc[0]):
            perm[c[k]] = j
        return tuple(perm[x] for x in c)

    cols = sorted({norm(c) for c in out})
    index = {c: i for i, c in enumerate(cols)}
    parent = list(range(len(cols)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def components(c, a, b):
        seen = set()
        comps = []
        for k in range(m):
            if k in seen or c[k] not in (a, b):
                continue
            comp = {k}
            stack = [k]
            while stack:
                e = stack.pop()
                for w in edges[e]:
                    if deg[w] == 1:
                        continue
                    for f in inc[w]:
                        if f not in comp and c[f] in (a, b):
                            comp.add(f)
                            stack.append(f)
            seen |= comp
            comps.append(comp)
        return comps

    for i, c in enumerate(cols):
        for a, b in ((0, 1), (0, 2), (1, 2)):
            comps = components(c, a, b)
            if len(comps) < 2:
                continue
            for comp in comps:
                new = list(c)
                for e in comp:
                    new[e] = a + b - new[e]
                j = index[norm(new)]
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[ri] = rj

    def word(c):
        mp, nxt, w = {}, 0, []
        for k in ring_ids:
            if c[k] not in mp:
                mp[c[k]] = nxt
                nxt += 1
            w.append(str(mp[c[k]]))
        return "".join(w)

    classes = {}
    for i, c in enumerate(cols):
        r = find(i)
        size, words = classes.get(r, (0, set()))
        words.add(word(c))
        classes[r] = (size + 1, words)
    return len(cols), sorted((s, sorted(w)) for s, w in classes.values())


def all_type_words():
    """The 60 parity-admissible ring words, grouped by singleton pattern (check)."""
    words = []
    for trip in range(3):
        for pos in permutations(range(5), 2):
            w = [trip] * 5
            others = [c for c in range(3) if c != trip]
            w[pos[0]], w[pos[1]] = others
            words.append(tuple(w))
    return sorted(set(words))


# ------------------------------------------------- ring-level (Birkhoff) check
def noncrossing_matchings(points):
    """Non-crossing perfect matchings of points listed in cyclic order."""
    if not points:
        return [[]]
    out = []
    first = points[0]
    for j in range(1, len(points), 2):
        inside, outside = points[1:j], points[j + 1:]
        for a in noncrossing_matchings(inside):
            for b in noncrossing_matchings(outside):
                out.append([(first, points[j])] + a + b)
    return out


def ring_closure(target, words, length=5):
    """Birkhoff-Heesch iteration with one colour pair at a time.

    A word joins the set when, for some pair of colours, every non-crossing
    pairing of its ring positions of those colours (the possible chains
    outside) allows switching a nonempty set of chains into the set.
    Returns the final set.
    """
    good = set(target)
    changed = True
    while changed:
        changed = False
        for w in words:
            if w in good:
                continue
            for a, b in ((0, 1), (0, 2), (1, 2)):
                pos = [i for i in range(length) if w[i] in (a, b)]
                ok_all = True
                for mt in noncrossing_matchings(pos):
                    found = False
                    for mask in range(1, 1 << len(mt)):
                        new = list(w)
                        for bit, (p, q) in enumerate(mt):
                            if mask >> bit & 1:
                                new[p] = a + b - new[p]
                                new[q] = a + b - new[q]
                        if tuple(new) in good:
                            found = True
                            break
                    if not found:
                        ok_all = False
                        break
                if ok_all:
                    good.add(w)
                    changed = True
                    break
    return good
