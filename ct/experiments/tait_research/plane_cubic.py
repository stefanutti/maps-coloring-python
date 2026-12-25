"""Plane cubic multigraphs as rotation systems, mergers and their inverses.

This module is independent of the main program on purpose: the experiments of
the Tait research note use it to check, without sharing code, statements that
the main program relies on.

Conventions
-----------
Edge ``k`` has the two darts ``2k`` and ``2k + 1``; ``d ^ 1`` is the other end
of dart ``d``.  ``tail[d]`` is the vertex where dart ``d`` starts and
``rot[v]`` lists the three darts at ``v`` in the cyclic order of the
embedding.  ``succ[d]`` is the dart after ``d`` in that order.  The dart after
``d`` along its face is ``succ[d ^ 1]``: walk along ``d`` to its head, then turn
to the next dart there.  Faces are the orbits of this map.

The corner of ``v`` between ``rot[v][i]`` and ``rot[v][i + 1]`` belongs to the
face of ``rot[v][i + 1]``.
"""
from __future__ import annotations

import random
from collections import deque


class PlaneCubic:
    """A connected plane cubic multigraph given by its rotation system."""

    __slots__ = ("tail", "rot", "succ", "n", "m", "_faces")

    def __init__(self, tail, rot):
        self.tail = list(tail)
        self.rot = [tuple(r) for r in rot]
        self.n = len(self.rot)
        self.m = len(self.tail) // 2
        succ = [0] * len(self.tail)
        for v, r in enumerate(self.rot):
            if len(r) != 3:
                raise ValueError(f"vertex {v} has degree {len(r)}")
            for i in range(3):
                if self.tail[r[i]] != v:
                    raise ValueError(f"dart {r[i]} listed at {v} starts at {self.tail[r[i]]}")
                succ[r[i]] = r[(i + 1) % 3]
        self.succ = succ
        self._faces = None

    # ------------------------------------------------------------------ basics
    def head(self, d):
        return self.tail[d ^ 1]

    def ends(self, k):
        return self.tail[2 * k], self.tail[2 * k + 1]

    def edges_at(self, v):
        return [d >> 1 for d in self.rot[v]]

    def faces(self):
        """Return ``(faces, face_of)``: faces as dart cycles, and the face of each dart."""
        if self._faces is None:
            face_of = [-1] * (2 * self.m)
            faces = []
            for d0 in range(2 * self.m):
                if face_of[d0] >= 0:
                    continue
                cycle = []
                d = d0
                while face_of[d] < 0:
                    face_of[d] = len(faces)
                    cycle.append(d)
                    d = self.succ[d ^ 1]
                faces.append(cycle)
            self._faces = (faces, face_of)
        return self._faces

    def face_lengths(self):
        return [len(f) for f in self.faces()[0]]

    def end_faces(self, k):
        """Faces of the corners at the ends of edge ``k`` that do not touch ``k``.

        Returns ``(A, B)``: ``A`` is the third face at the tail of dart ``2k``,
        ``B`` the third face at the tail of dart ``2k + 1``.
        """
        _, face_of = self.faces()
        out = []
        for d in (2 * k, 2 * k + 1):
            r = self.rot[self.tail[d]]
            i = r.index(d)
            out.append(face_of[r[(i + 2) % 3]])
        return tuple(out)

    def is_admissible(self, k):
        """True when the two faces of edge ``k`` are distinct and share only ``k``.

        For a connected bridgeless graph this means that ``k`` lies in no
        2-edge cut, so the merger across ``k`` stays in the class.
        """
        faces, face_of = self.faces()
        a, b = face_of[2 * k], face_of[2 * k + 1]
        if a == b or self.n <= 2:
            return False
        ea = {d >> 1 for d in faces[a]}
        eb = {d >> 1 for d in faces[b]}
        return ea & eb == {k}

    def admissible_edges(self):
        return [k for k in range(self.m) if self.is_admissible(k)]

    # -------------------------------------------------------------- invariants
    def check_class(self):
        """Raise if the graph is not a connected, loopless, bridgeless plane cubic graph."""
        if 3 * self.n != 2 * self.m:
            raise AssertionError("not cubic")
        for k in range(self.m):
            u, v = self.ends(k)
            if u == v:
                raise AssertionError(f"loop at edge {k}")
        faces, face_of = self.faces()
        if self.n - self.m + len(faces) != 2:
            raise AssertionError("Euler characteristic is not 2: not a connected plane map")
        for k in range(self.m):
            if face_of[2 * k] == face_of[2 * k + 1]:
                raise AssertionError(f"edge {k} is a bridge (same face on both sides)")
        return True

    # ----------------------------------------------------------------- mergers
    def merge(self, k):
        """Delete edge ``k`` and suppress its two ends.

        Returns ``(G2, info)``.  ``info['x']`` and ``info['y']`` are the edges of
        ``G2`` through the tail of ``2k`` and through the tail of ``2k + 1``;
        they coincide when ``k`` lies on a digon.  ``info['chain'][j]`` lists the
        edges of ``self`` that make up edge ``j`` of ``G2``, in order from the
        tail of dart ``2j`` of ``G2``.  ``info['vertex']`` maps the vertices of
        ``G2`` to those of ``self``.
        """
        u, v = self.ends(k)
        removed = (u, v)
        survivors = [w for w in range(self.n) if w != u and w != v]
        new_index = {w: i for i, w in enumerate(survivors)}

        def other_dart(w, d):
            for z in self.rot[w]:
                if z != d and (z >> 1) != k:
                    return z
            raise AssertionError("suppressed vertex without a second dart")

        dart_new = {}
        new_tail = []
        chains = []
        through = []
        for w in survivors:
            for d in self.rot[w]:
                if d in dart_new:
                    continue
                path = []
                chain = [d >> 1]
                f = d ^ 1
                while self.tail[f] in removed:
                    path.append(self.tail[f])
                    f = other_dart(self.tail[f], f) ^ 1
                    chain.append(f >> 1)
                if f == d:
                    raise AssertionError("suppression closed a cycle on itself")
                j = len(new_tail) // 2
                dart_new[d] = 2 * j
                dart_new[f] = 2 * j + 1
                new_tail += [new_index[w], new_index[self.tail[f]]]
                chains.append(chain)
                through.append(path)
        new_rot = [tuple(dart_new[d] for d in self.rot[w]) for w in survivors]
        g2 = PlaneCubic(new_tail, new_rot)
        x = next(j for j, p in enumerate(through) if u in p)
        y = next(j for j, p in enumerate(through) if v in p)
        for j in range(g2.m):
            a, b = g2.ends(j)
            if a == b:
                raise AssertionError("merger created a loop; edge was not admissible")
        return g2, {"x": x, "y": y, "digon": x == y, "chain": chains,
                    "vertex": survivors, "u": u, "v": v}

    # ------------------------------------------------------------------- duals
    def dual_adjacency(self):
        faces, face_of = self.faces()
        adj = [[] for _ in faces]
        for k in range(self.m):
            a, b = face_of[2 * k], face_of[2 * k + 1]
            adj[a].append((b, k))
            adj[b].append((a, k))
        return adj

    def dual_distances(self, source, banned=None):
        """BFS distances between faces in the dual, never entering ``banned``."""
        adj = self.dual_adjacency()
        dist = [-1] * len(adj)
        dist[source] = 0
        queue = deque([source])
        while queue:
            a = queue.popleft()
            for b, _ in adj[a]:
                if dist[b] < 0 and b != banned:
                    dist[b] = dist[a] + 1
                    queue.append(b)
        return dist

    def kappa(self, x, y):
        """Size of the smallest edge cut that contains both edges ``x`` and ``y``.

        A minimal cut is a cycle of the dual.  When ``x`` and ``y`` lie on a
        common face ``M``, a dual cycle through both crosses ``M`` once, so the
        answer is ``2 + d`` with ``d`` the dual distance, avoiding ``M``,
        between the faces across ``x`` and ``y``.  Returns ``None`` when no cut
        contains both edges.
        """
        if x == y:
            return None
        _, face_of = self.faces()
        fx = {face_of[2 * x], face_of[2 * x + 1]}
        fy = {face_of[2 * y], face_of[2 * y + 1]}
        common = fx & fy
        if len(common) == 2:
            return 2
        if not common:
            raise ValueError("x and y do not lie on a common face")
        (mface,) = common
        (ax,) = fx - common
        (by,) = fy - common
        if ax == by:
            return 2
        dist = self.dual_distances(ax, banned=mface)
        return None if dist[by] < 0 else 2 + dist[by]

    # ------------------------------------------------------------- insertions
    def insert(self, d1, d2):
        """Inverse of a merger: return a new graph with one more edge.

        ``d1`` and ``d2`` are darts of the same face ``M``.  The edges of ``d1``
        and ``d2`` are subdivided by new vertices ``u`` and ``v`` and the new
        edge ``uv`` is drawn inside ``M``.  When ``d1 == d2`` the edge is
        subdivided twice and the new edge is parallel to the middle piece, which
        creates a digon.  The new edge is the last one, ``m``.
        """
        tail = list(self.tail)
        succ = list(self.succ)
        n = self.n
        m = self.m
        _, face_of = self.faces()
        if face_of[d1] != face_of[d2]:
            raise ValueError("darts are not on a common face")

        def new_edge(t0, t1):
            nonlocal m
            j = m
            m += 1
            tail.extend([t0, t1])
            succ.extend([0, 0])
            return j

        def subdivide(d, w):
            """Split the edge of dart d at new vertex w; d keeps its tail.

            Returns the new dart from w to the old head of d.
            """
            old_back = d ^ 1
            b = tail[old_back]
            j = new_edge(w, b)
            p, pb = 2 * j, 2 * j + 1
            # pb replaces old_back in the rotation at b (three darts, so the
            # predecessor of old_back is its successor's successor)
            pred = succ[succ[old_back]]
            succ[pred] = pb
            succ[pb] = succ[old_back]
            tail[old_back] = w
            return p

        if d1 != d2:
            u, v = n, n + 1
            p = subdivide(d1, u)
            q = subdivide(d2, v)
            s = 2 * new_edge(u, v)
            # rotation at u: d1^1 -> s -> p ; at v: d2^1 -> s^1 -> q
            succ[d1 ^ 1], succ[s], succ[p] = s, p, d1 ^ 1
            succ[d2 ^ 1], succ[s ^ 1], succ[q] = s ^ 1, q, d2 ^ 1
        else:
            u, v = n, n + 1
            r = subdivide(d1, u)       # u -> v (middle piece, for now u -> old head)
            q = subdivide(r, v)        # v -> old head
            s = 2 * new_edge(u, v)
            # u: d1^1 -> s -> r ; v: r^1 -> s^1 -> q
            succ[d1 ^ 1], succ[s], succ[r] = s, r, d1 ^ 1
            succ[r ^ 1], succ[s ^ 1], succ[q] = s ^ 1, q, r ^ 1
        rot = []
        for w in range(n + 2):
            rot.append(None)
        for d in range(len(tail)):
            w = tail[d]
            if rot[w] is None:
                cyc = [d]
                z = succ[d]
                while z != d:
                    cyc.append(z)
                    z = succ[z]
                rot[w] = tuple(cyc)
        return PlaneCubic(tail, rot)

    def face_dart_at(self, d, steps):
        """The dart ``steps`` positions after ``d`` along its face."""
        for _ in range(steps):
            d = self.succ[d ^ 1]
        return d


# ---------------------------------------------------------------- constructors
def theta():
    """Two vertices joined by three parallel edges."""
    tail = [0, 1, 0, 1, 0, 1]
    rot = [(0, 2, 4), (5, 3, 1)]
    return PlaneCubic(tail, rot)


def from_neighbour_lists(adj):
    """Simple plane cubic graph from neighbour lists in rotation order."""
    dart = {}
    tail = []
    for v, nbrs in enumerate(adj):
        for w in nbrs:
            if (v, w) in dart:
                raise ValueError("parallel edges need explicit darts")
            if (w, v) in dart:
                dart[(v, w)] = dart[(w, v)] ^ 1
            else:
                j = len(tail) // 2
                dart[(v, w)] = 2 * j
                tail.extend([v, w])
    rot = [tuple(dart[(v, w)] for w in nbrs) for v, nbrs in enumerate(adj)]
    return PlaneCubic(tail, rot)


def from_faces(faces):
    """Graph from the repository's face lists: each face is a cycle of ``[u, v]`` pairs.

    Every edge must occur once in each direction.  Vertex labels can be any
    hashable values; they are renumbered in order of first appearance.
    """
    label = {}
    for face in faces:
        for e in face:
            for w in (e[0], e[1]):
                if w not in label:
                    label[w] = len(label)
    dart = {}
    tail = []
    for face in faces:
        for e in face:
            a, b = label[e[0]], label[e[1]]
            if (a, b) in dart:
                raise ValueError("directed edge repeated: parallel edges are not supported here")
            if (b, a) in dart:
                dart[(a, b)] = dart[(b, a)] ^ 1
            else:
                j = len(tail) // 2
                dart[(a, b)] = 2 * j
                tail.extend([a, b])
    succ = {}
    for face in faces:
        k = len(face)
        for i in range(k):
            a, b = label[face[i][0]], label[face[i][1]]
            b2, c = label[face[(i + 1) % k][0]], label[face[(i + 1) % k][1]]
            assert b == b2, "face is not a closed walk"
            succ[dart[(b, a)]] = dart[(b, c)]
    rot = [None] * len(label)
    for d in range(len(tail)):
        w = tail[d]
        if rot[w] is None:
            cyc = [d]
            z = succ[d]
            while z != d:
                cyc.append(z)
                z = succ[z]
            rot[w] = tuple(cyc)
    return PlaneCubic(tail, rot), {v: k for k, v in label.items()}


def read_planar_code(data):
    """Parse plantri's planar_code (graphs up to 255 vertices).

    Returns a list of neighbour lists, 0-based, in plantri's (clockwise) order.
    """
    header = b">>planar_code<<"
    pos = len(header) if data.startswith(header) else 0
    graphs = []
    while pos < len(data):
        n = data[pos]
        pos += 1
        if n == 0:
            raise ValueError("graphs with more than 255 vertices are not supported")
        adj = []
        for _ in range(n):
            nbrs = []
            while data[pos] != 0:
                nbrs.append(data[pos] - 1)
                pos += 1
            pos += 1
            adj.append(nbrs)
        graphs.append(adj)
    return graphs


def dual_of_triangulation(adj):
    """The cubic dual of a plane triangulation given by neighbour lists (plantri order).

    Faces of the triangulation become vertices.  Vertex ``w`` of the
    triangulation becomes the face of the dual that surrounds it, returned in
    ``face_of_vertex``.
    """
    n = len(adj)
    pos = [{w: i for i, w in enumerate(adj[v])} for v in range(n)]
    tri_id = {}
    tris = []
    for v in range(n):
        for i, w in enumerate(adj[v]):
            # the face to one side of the directed edge v->w: v, w, next of v after w
            x = adj[v][(i + 1) % len(adj[v])]
            key = frozenset((v, w, x))
            if key not in tri_id:
                tri_id[key] = len(tris)
                tris.append((v, w, x))
    # dual edges: one per triangulation edge, joining the faces on its two sides
    def face_left(v, w):
        i = pos[v][w]
        x = adj[v][(i + 1) % len(adj[v])]
        return tri_id[frozenset((v, w, x))]

    darts = {}
    tail = []
    for v in range(n):
        for w in adj[v]:
            if v < w:
                f1 = face_left(v, w)
                f2 = face_left(w, v)
                j = len(tail) // 2
                darts[(v, w)] = 2 * j       # dart at f1 crossing v->w
                darts[(w, v)] = 2 * j + 1   # dart at f2
                tail.extend([f1, f2])
    # rotation at a dual vertex (triangle v,w,x): the three crossing darts
    rot = [None] * len(tris)
    for t, (v, w, x) in enumerate(tris):
        # triangle edges in the order of the face walk; the dual dart at t
        # crossing edge (a,b) is darts[(a,b)] if t is the face left of a->b
        cyc = []
        for a, b in ((v, w), (w, x), (x, v)):
            d = darts[(a, b)]
            if tail[d] != t:
                d = darts[(b, a)]
            cyc.append(d)
        rot[t] = tuple(cyc)
    g = PlaneCubic(tail, rot)
    faces, face_of = g.faces()
    face_of_vertex = {}
    for v in range(n):
        w = adj[v][0]
        face_of_vertex[v] = face_of[darts[(v, w)]]
    return g, face_of_vertex


# --------------------------------------------------------------- random maps
def random_growth(start, steps, rng, min_face=None):
    """Grow ``start`` by random insertions (inverse mergers).

    With ``min_face`` set, only insertions that keep every face of length at
    least ``min_face`` are allowed: the face must be long enough and both new
    faces at least ``min_face`` long.  Faces never shrink under insertion.
    """
    g = start
    for _ in range(steps):
        for _attempt in range(1000):
            d1 = rng.randrange(2 * g.m)
            faces, face_of = g.faces()
            length = len(faces[face_of[d1]])
            if min_face is None:
                j = rng.randrange(length)
                d2 = g.face_dart_at(d1, j)
                g = g.insert(d1, d2)
                break
            lo, hi = min_face - 2, length - min_face + 2
            if lo <= hi:
                j = rng.randint(lo, hi)
                d2 = g.face_dart_at(d1, j)
                g = g.insert(d1, d2)
                break
        else:
            raise RuntimeError("no insertion keeps the minimum face length")
    return g


def relabel_randomly(g, rng):
    """Same map with vertices and edges renumbered at random (tests order effects)."""
    vperm = list(range(g.n))
    rng.shuffle(vperm)
    eperm = list(range(g.m))
    rng.shuffle(eperm)
    flip = [rng.random() < 0.5 for _ in range(g.m)]

    def nd(d):
        k, end = d >> 1, d & 1
        return 2 * eperm[k] + (end ^ flip[k])

    tail = [0] * (2 * g.m)
    for d in range(2 * g.m):
        tail[nd(d)] = vperm[g.tail[d]]
    rot = [None] * g.n
    for v in range(g.n):
        rot[vperm[v]] = tuple(nd(d) for d in g.rot[v])
    return PlaneCubic(tail, rot)


def to_edge_lines(g):
    return [g.ends(k) for k in range(g.m)]


if __name__ == "__main__":
    rng = random.Random(1)
    g = random_growth(theta(), 20, rng)
    g.check_class()
    print(g.n, g.m, sorted(g.face_lengths()))
