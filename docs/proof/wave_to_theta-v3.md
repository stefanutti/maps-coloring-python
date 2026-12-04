# Even-face wave reduction of bridgeless plane cubic multigraphs to Theta

**A self-contained structural proof for independent mathematical review**  
**Version 3 · 2 December 2026**  
**Status** · Proof draft awaiting independent review.

## Abstract

Every finite, connected, loopless, bridgeless plane cubic multigraph reduces to the theta graph $\Theta$, which consists of two vertices joined by three parallel edges. The reduction propagates one even face at a time, the **active wave**. Each continuation absorbs either one even neighbour or two odd neighbours. An adjacent digon can be absorbed as an even neighbour, shortening the wave by two. When the active face itself becomes a digon, its reduction ends the wave. Between waves the algorithm reduces any remaining digons, stopping as soon as the graph reaches $\Theta$.

The local continuation theorem applies to every even face of length at least four, including in graphs with digons. Its proof uses a dual-cycle criterion for safety, an interval lemma for repeated neighbours, and a separation argument for four distinct neighbours. Every move removes two or four vertices, so the reduction terminates. The reconstruction of a Tait colouring along the reverse sequence remains open.

## Review status

| Item | Status |
|---|---|
| Structural reduction to $\Theta$ | Proof given in Theorems 1–3. Independent review pending. |
| Points for independent review | The face-length count in Lemma 5 and the dual arguments in Lemmas 7–9. |
| Tait-colouring reconstruction | Establish a compatible lift through successive inverse moves along a suitable reduction trace. |
| Exploratory sampling in §9 | Independent reproduction pending. The proofs use only the graph-theoretic arguments in §§1–6. |

## 1. Setting and operations

All graphs are finite. A **plane multigraph** has a fixed embedding in the sphere, and parallel edges are distinct edges. **Cubic** means every vertex has degree 3, counting multiplicity. $\mathcal C$ denotes the class of connected, loopless, bridgeless plane cubic multigraphs. $|V|$ is always even. The only member of $\mathcal C$ with two vertices is $\Theta$.

A **face** is a component of the complement of the embedded graph. Its **length** $|F|$ is the number of edge occurrences in its boundary walk. An $F_k$ is a face of length $k$. A face of length two is a **digon**. A **cut** is the set $\delta(S)$ of edges with exactly one endpoint in $S$, where $\emptyset\ne S\subsetneq V$. A **bond** is an inclusion-minimal nonempty cut.

**Suppression** of a degree-2 vertex $x$ with neighbours $p,q$ replaces the path $p-x-q$ by a single edge $pq$ drawn along it.

**Merger across a set of edges $X$.** Delete the edges of $X$ and suppress their endpoints, which have degree 2 after deletion. The selected edges have disjoint endpoints, and the embedding is inherited. A merger is **safe** if its result lies in $\mathcal C$. The algorithm uses three operations.

- A **single merger** deletes an edge $e$ to merge the two faces on its sides.
- A **double merger** at $W$ deletes two nonincident boundary edges $e,f$ to merge $W$ with two distinct faces $B,C$, one across each edge. Lemma 7 checks safety for the pair $\{e,f\}$.
- A **digon reduction** deletes one edge of a digon and suppresses its two vertices. If the digon has vertices $u,v$ and external neighbours $a,b$, the operation replaces the two-pole $a-u\rightrightarrows v-b$ by a single edge $ab$. Either digon edge gives the same embedded result up to the identity of the replacement edge.

The **active wave** is a distinguished even face $W$. After a merger that continues the wave, its new face is the face containing the old interior of $W$. If the active face itself is reduced as a digon, its separate boundary disappears and the wave ends.

## 2. Elementary structural facts

### Lemma 1 (facial boundaries and corners)

In every $G\in\mathcal C$, each edge has two distinct incident faces, every facial boundary is a cycle (possibly of length two), and the three corners at each vertex belong to distinct faces. If two faces share a vertex, they share an edge incident with that vertex.

*Proof.* Every edge lies on a cycle because $G$ is bridgeless. The two sides of the edge lie on opposite sides of the cycle, so they belong to distinct faces. At a cubic vertex, any two distinct corners share an incident edge. Thus each corner belongs to a different face, and two faces meeting at the vertex share the edge between their corners. In a connected plane graph on the sphere each face has a single boundary walk obtained by following the cyclic orders at the vertices. A repeated vertex on that walk would use two different corners of the same face, which is impossible here. The boundary walk is therefore a cycle. $\square$

### Lemma 2 (parallel edges bound digons)

Let $G\in\mathcal C$ with $G\ne\Theta$. Every pair of parallel edges bounds a facial digon. In particular, a digon-free member of $\mathcal C$ is a simple graph.

*Proof.* Let $x,y$ be joined by two parallel edges. Since $G\ne\Theta$, they are joined by exactly two. The 2-cycle they form is a Jordan curve. Each of $x$ and $y$ has one further edge, $g_x$ and $g_y$.

At least one region of the curve contains a vertex because $G\ne\Theta$. Its connections to the rest of the graph pass through $g_x$ or $g_y$. If only one of them enters that region, it is a bridge. Thus both enter the same region. The other region has no vertices or edges in its interior and is a face of length 2. $\square$

### Lemma 3 (dual criterion for safe deletion)

Draw the plane dual $D=G^*$ with each dual edge $e^*$ crossing its corresponding primal edge $e$ once and meeting no other primal edge. The dual is connected and loopless. For $X\subseteq E(G)$, write $X^*=\{e^*:e\in X\}$. The graph $G-X$ is connected and bridgeless exactly when every cycle of $D$ contains at least two edges outside $X^*$. Cycles of length two are included.

*Proof.* The graph $G-X$ is connected and bridgeless exactly when $|\delta(S)\setminus X|\ge2$ for every nonempty proper vertex set $S$. A cut with zero surviving edges gives disconnection. A cut with one surviving edge gives a bridge if the graph is connected.

Every dual cycle is a Jordan curve. It separates the primal vertices into two sets, and the primal edges it crosses are exactly the cut between those sets. Conversely, the edges dual to any nonempty primal cut form a nonempty subgraph of even degree at every dual vertex. A walk around the corresponding primal face changes shores an even number of times. This even-degree subgraph contains a cycle, so a cut with at most one surviving edge yields a dual cycle with at most one edge outside $X^*$. These two implications give the criterion.

They also give bond–cycle duality. If a primal cut is a bond, the cut given by a dual cycle within it must exhaust it. Conversely, if the dual edges of a cut form a cycle, a proper nonempty subcut would give a cycle contained in a proper subset of the edges of that cycle, which is impossible. $\square$

### Lemma 4 (suppression)

Let $H$ be a connected, bridgeless, loopless plane multigraph with all degrees in $\{2,3\}$ and at least one vertex of degree 3. Suppressing all degree-2 vertices yields a member of $\mathcal C$ with the same faces.

*Proof.* The handshake lemma gives at least two degree-3 vertices. The edges of $H$ split into paths whose internal vertices have degree 2 and whose ends have degree 3, initially allowing the two ends of a path to coincide. A cycle made entirely of degree-2 vertices would be a separate component. If a path returned to the same degree-3 vertex, its cycle would be attached to the rest of the graph by that vertex's third edge, which would be a bridge. Hence the ends are distinct.

Regard each such path as one edge along the same embedded arc. This preserves connectivity, the three incidences at each surviving vertex, and the components of the complement. Every path lies on a cycle because each of its edges lies on a cycle and the degree-2 vertices force the cycle to follow the whole path. After suppression the corresponding edge still lies on a cycle. Thus the result is loopless, cubic and bridgeless. $\square$

### Lemma 5 (face bookkeeping)

Let $G\in\mathcal C$, let $W$ be a face of length $L$, and let $k\in\{1,2\}$. Let $B_1,\dots,B_k$ be distinct faces other than $W$ satisfying these conditions.

1. Each $B_j$ shares exactly one edge $e_j$ with $W$.
2. If $k=2$, $B_1$ and $B_2$ share no edge.

Suppose $G-\{e_1,\dots,e_k\}$ is connected and bridgeless, and has at least one vertex of degree 3. Then the merger across $\{e_j\}$ lies in $\mathcal C$. The merger removes $2k$ vertices. In the result, $W,B_1,\dots,B_k$ have become one face of length

$$
L' \;=\; L+\sum_{j}|B_j|-4k ,
$$

and every other face survives, shortened by the number of suppressed vertices on it.

*Proof.* By Lemma 1, any common vertex of $W$ and $B_j$ is incident with a shared edge. Thus $W$ and $B_j$ share only the endpoints of $e_j$. For $k=2$, the same argument gives that $B_1$ and $B_2$ are vertex-disjoint, so $e_1$ and $e_2$ are nonincident. The deletion creates exactly $2k$ degree-2 vertices, all of which are suppressed. Lemma 4 gives membership in $\mathcal C$.

Deleting $e_1$ joins the two facial cycles $W$ and $B_1$ along their single common edge. The result is a face bounded by the cycle $(\partial W-e_1)\cup(\partial B_1-e_1)$, of length $L+|B_1|-2$. If $k=2$, this face shares exactly the edge $e_2$ with $B_2$, and deleting $e_2$ adds $|B_2|-2$.

Now take an endpoint $x$ of some $e_j$. The third face $R_x$ at $x$ differs from $W$ and $B_j$ by Lemma 1. If $k=2$, it also differs from $B_{3-j}$ because $B_1$ and $B_2$ are vertex-disjoint. After deletion, one corner at $x$ belongs to the merged face and the other to $R_x$. Suppressing $x$ therefore removes exactly one edge occurrence from each of these two boundaries. The merged face loses a further $2k$ occurrences, for a final length of $L+\sum_{j=1}^k|B_j|-4k$. $\square$

## 3. Planar-dual tools

Let $w$ be the dual vertex of a face $W$ of length $L$. The rotation at $w$ lists the dual edges $\varepsilon_1,\dots,\varepsilon_L$ in the cyclic order of $\partial W$. Use $A_1,\dots,A_L$ for their far endpoints, identifying each dual vertex with its primal face when convenient. An entry is **unique** if it occurs exactly once in this list. Thus a unique neighbour shares exactly one edge with $W$.

The dual has no loops, so $A_i\ne w$. Consecutive entries $A_i,A_{i+1}$ are distinct, including the last and first. At the common primal vertex they occupy the other two corners alongside $W$, and the third incident edge separates them (Lemma 1).

### Lemma 6 (single-merger criterion)

An edge $e$ belongs to no 2-edge cut if and only if its two incident faces share only $e$. In this case, if $G\ne\Theta$, their single merger is safe and the new face has length $L+|B|-4$, where $L, |B|$ are the two original face lengths.

*Proof.* In a bridgeless graph every cut of size two is a bond, since a smaller nonempty cut would be a bridge. By Lemma 3 such a cut through $e$ is a dual 2-cycle through $e^*$, which exists exactly when there is another edge between the same two dual vertices. In its absence every dual cycle has at least two edges outside $\{e^*\}$, so $G-e$ is connected and bridgeless. Since $G\ne\Theta$, at least two vertices of degree 3 remain. Lemma 5 gives the result. $\square$

**Corollary (digon reduction).** In $G\in\mathcal C$ with $G\ne\Theta$, every digon reduction is safe and removes two vertices. The two faces across the digon's edges are distinct, and each becomes two edges shorter. All other surviving face lengths are unchanged. In particular, every surviving face keeps its parity.

*Proof.* Let $e_1,e_2$ bound the digon, with faces $P,Q$ across them, respectively. Lemma 1 gives $P\ne Q$. The digon and $P$ share only $e_1$, so Lemma 6 makes the merger across $e_1$ safe. The corresponding face has length $|P|+2-4=|P|-2$. At both endpoints of $e_1$, the third face is $Q$, so Lemma 5 gives the decrease of two on $Q$ and leaves the other surviving faces unchanged. The remaining digon edge and its two attachment edges form the path that becomes $ab$. Its endpoints are distinct by Lemma 4. Deleting $e_2$ instead replaces the same embedded two-pole by one edge, up to the identity of that edge. $\square$

### Lemma 7 (double-merger criterion)

Let $B\ne C$ be unique neighbours of $W$ that are nonadjacent in the entire dual $D$. Let $e,f$ be their shared edges with $W$. Then $e,f$ have disjoint endpoints and $G-\{e,f\}$ is connected and bridgeless. If $|V(G)|\ge6$, the double merger is safe and produces a face of length $L+|B|+|C|-8$.

*Proof.* The faces $B,C$ share no edge and are therefore vertex-disjoint by Lemma 1. This makes $e,f$ nonincident. A dual cycle with fewer than two edges outside $\{e^*,f^*\}$ would have length two or three. A 2-cycle containing either selected edge is impossible because each selected dual edge is the only one between its endpoints. A 3-cycle would have to contain both selected edges $wB,wC$ and therefore an edge joining $B$ and $C$, contrary to the hypothesis. Lemma 3 gives safe deletion. Since $e,f$ have four distinct endpoints, at least two vertices of degree 3 remain when $|V(G)|\ge6$. Lemma 5 now gives safe suppression and the face length. $\square$

**Four-vertex case.** Take two disjoint digons on vertices $a,b$ and $c,d$, and join them by $ac$ and $bd$. A quadrilateral face between them meets each digon along one edge. Deleting those two edges leaves a 4-cycle, with all vertices of degree 2. This illustrates the need for a surviving degree-3 vertex when passing from safe deletion to a cubic result. In Theorem 2 the faces $B,C$ are disjoint odd cycles, which provide at least six vertices.

### Lemma 8 (interval lemma)

Suppose $A_i=A_j=A$ for positions $i\ne j$.

**(a)** Each of the two open cyclic arcs $(i,j)$ and $(j,i)$ contains an entry that is unique in the whole list.

**(b)** If $B\ne A$ occurs in $(i,j)$ and $C\ne A$ occurs in $(j,i)$, then $B$ and $C$ are distinct and nonadjacent in $D$.

*Proof.* **Separation principle.** Let $\varepsilon_k,\varepsilon_l$ be two distinct dual edges joining $w$ to the same vertex $A'$. Their union $J_{k,l}$ is a simple closed curve, because $A'\ne w$. Near $w$, the curve splits a small disc into two sectors. The edges $\varepsilon_m$ with $m\in(k,l)$ leave $w$ into one sector, and those with $m\in(l,k)$ into the other.

Take $m\notin\{k,l\}$ with $A_m\ne A'$. Distinct edges of a plane graph meet only at common endpoints, so $\varepsilon_m$ meets $J_{k,l}$ only at $w$. The rest of $\varepsilon_m$ is connected and stays in the open region it enters at $w$. Consequently $A_m$ lies in that region, and any occurrence of that same vertex must be in the same sector of the rotation. An edge joining a vertex of one open region to a vertex of the other would cross $J_{k,l}$, which planarity forbids.

(a) Work first in the arc $(i,j)$. Among all pairs of positions $k,l$ in the closed arc $[i,j]$ with $k$ before $l$ and $A_k=A_l$, choose one with the fewest positions strictly between them. The pair $(i,j)$ qualifies, so a choice exists. The open arc $(k,l)$ is nonempty because consecutive entries differ.

By minimality, the entries in $(k,l)$ are pairwise distinct and all differ from $A_k$. Any repetition would give a closer pair. By the separation principle applied to $J_{k,l}$, none of them occurs in $(l,k)$. Each of them is therefore unique in the whole list, and each lies in $(i,j)$. Applying the argument to the closed arc $[j,i]$ gives a unique entry in $(j,i)$.

(b) Apply the separation principle to $J_{i,j}$. $B$ and $C$ are neither $w$ nor $A$, and they lie in different regions. $\square$

The two chosen occurrences of $A$ can be arbitrary. The minimising pair may itself have entry $A$, even when further occurrences lie between the original two positions.

### Lemma 9 (four distinct neighbours)

If the entries at four cyclically consecutive positions $1,2,3,4$ are pairwise distinct, then at least one of the pairs $\{A_1,A_3\}$ and $\{A_2,A_4\}$ is nonadjacent in $D$.

*Proof.* Suppose an edge $g$ joins $A_1$ and $A_3$. Then $\Gamma=\varepsilon_1\cup g\cup\varepsilon_3$ is a simple closed curve through the three distinct vertices $w,A_1,A_3$. The edges $\varepsilon_2$ and $\varepsilon_4$ leave $w$ in opposite sectors of $\Gamma$. They do not meet $\Gamma$ elsewhere, because their far endpoints $A_2,A_4\notin\{w,A_1,A_3\}$. So $A_2$ and $A_4$ lie in different regions, and no edge joins them. $\square$

## 4. Existence of a safe initial merger

### Theorem 1 (initial merger)

Let $G\in\mathcal C$ be digon-free. Then $G$ has an edge $e$ satisfying both conditions.

- The two faces $P,Q$ at $e$ have lengths of the same parity.
- The edge $e$ lies in no 2-edge cut.

The single merger across $e$ is safe, removes two vertices, and produces an even face of length $|P|+|Q|-4$.

*Proof.* At any vertex the three faces are distinct by Lemma 1, and two of them have the same parity. The edge at that vertex separating these two faces satisfies the parity condition. It remains to find a vertex whose incident edges all avoid 2-edge cuts.

If $G$ has no 2-edge cut, any vertex will do.

Otherwise, among all shores of all 2-edge cuts, both shores of each cut included, choose a shore $S$ of minimum size. Counting degrees gives $3|S|=2|E(S)|+2$, so $|S|$ is even. If $|S|=2$, the two vertices of $S$ are joined by two parallel edges, which bound a digon by Lemma 2. That is excluded, so $|S|\ge4$.

No edge internal to $S$ lies in a 2-edge cut. Suppose such an edge lies in the cut $\delta(T)$ of size 2. Both $S\cap T$ and $S\setminus T$ are nonempty. Choose the shore $T$ to omit a fixed vertex outside $S$, so $S\cup T$ is proper. Cut submodularity gives

$$
|\delta(S\cap T)|+|\delta(S\cup T)|\le |\delta(S)|+|\delta(T)|=4.
$$

Each of the cuts on the left has size at least 2 by bridgelessness. Hence $S\cap T$ is a smaller shore of a 2-edge cut, contrary to minimality.

Only two edges leave $S$, so at most two vertices of $S$ meet them. Since $|S|\ge4$, some $v\in S$ has all three of its edges inside $S$. Take $e$ at $v$ as above.

Lemma 6 shows that $P,Q$ share only $e$ and that their merger is safe. Its length $|P|+|Q|-4$ is even. $\square$

**Why the initial theorem requires a digon-free graph.** Replace every edge of $K_4$ by the two-pole $u-x\rightrightarrows y-v$. The result has 16 vertices and 24 edges, and its faces are six digons and four $F_9$'s. Every edge between two $F_9$'s lies in a 2-edge cut $\{ux,yv\}$. Every other edge separates an $F_2$ from an $F_9$, which have different parities. Hence this graph has no safe single merger between faces of the same parity. The normalisation in §6 ensures that Theorem 1 applies at a restart.

## 5. Wave continuation

### Theorem 2 (local continuation)

Let $G\in\mathcal C$, and let $W$ be a face of even length $L\ge4$. Digons elsewhere in $G$ are allowed. At least one of the following moves is available.

1. **Single merger.** Some even face $B$ shares exactly one edge with $W$. The single merger across that edge is safe, and the wave becomes an even face of length $L+|B|-4$.
2. **Double merger.** Two odd faces $B\ne C$ are unique neighbours of $W$ and are nonadjacent in $G^*$. The double merger is safe, and the wave becomes an even face of length $L+|B|+|C|-8\ge2$.

*Proof.* Since $L\ge4$, the graph differs from $\Theta$. If some even neighbour occurs exactly once in the list, Lemma 6 gives alternative 1. Otherwise, every unique neighbour of $W$ is odd.

- **Some entry repeats,** say $A_i=A_j$. Lemma 8(a) gives a unique entry $B$ in the arc $(i,j)$ and a unique entry $C$ in the arc $(j,i)$. Both differ from $A$, and by Lemma 8(b) they are distinct and nonadjacent. Both are odd.
- **No entry repeats.** The entries at positions $1,\dots,4$ are distinct, which uses $L\ge4$. Lemma 9 yields a nonadjacent pair of unique entries, both odd.

In both cases Lemma 7 applies, and $|B|,|C|\ge3$ gives $|V|\ge6$. The length $L+|B|+|C|-8$ is even, and at least $4+3+3-8=2$. $\square$

**Adjacent digons.** The two faces across a digon's edges are distinct by Lemma 1. Thus a digon adjacent to $W$ is always a unique even neighbour. Absorbing it performs the digon reduction and continues the same wave with length $L-2$. If the new length is two, the resulting digon is the active face. Giving adjacent digons priority is optional. During an active wave, digons elsewhere in the graph may be left in place.

## 6. The essential-wave algorithm

There is one active wave at a time. Each merger during the wave uses its boundary. The algorithm clears the active face only when it reduces that face as a digon. Digon reductions elsewhere occur between waves, or before the first wave is started.

```text
Input: G in C, with its plane embedding
W := NONE
while G is not Theta:
    if W = NONE:
        if G contains a digon D:
            G := reduce_digon(G, D)
        else:
            choose an initial edge e by Theorem 1
            G, W := single_merger(G, e)
    else if length(W) = 2:
        G := reduce_digon(G, W)
        W := NONE
    else if some even face B shares exactly one edge with W:
        let e be the sole common edge of W and B
        G, W := single_merger(G, e)
    else:
        choose B, C as in Theorem 2 and let e, f be their edges on W
        G, W := double_merger(G, e, f)
return G
```

### Theorem 3 (global reduction)

For every $G\in\mathcal C$, the algorithm terminates at $\Theta$.

*Proof.* Every state other than $\Theta$ admits an operation. With no active wave, the digon reduction corollary applies while a digon exists, and Theorem 1 applies once the graph is digon-free. With an active digon wave, the same corollary reduces that digon. With an active wave of length at least 4, Theorem 2 supplies a continuation.

Every operation keeps the graph in $\mathcal C$ and removes two or four vertices. The vertex count is a positive even integer, so there are at most $(|V(G)|-2)/2$ operations from the input graph. Since every nonterminal state has a move, the process reaches $\Theta$. $\square$

**Structural reachability with unrestricted choices.** The loop that reduces any available digon and otherwise performs one Theorem 1 merger also reaches $\Theta$, by the same descent in the vertex count. Theorem 2 supplies the additional guarantee that each move during a wave can be chosen on its boundary until the active face becomes a digon.

## 7. Worked example (12 → 2 vertices)

**$G_{10}$.** Start from the triangular prism with triangles $(0,1,2)$ and $(3,4,5)$ and rungs $03,14,25$. Here $ij$ denotes the edge between vertices $i$ and $j$. Replace the rung $25$ by the following diamond two-pole.

```text
delete 2-5;  add 2-6, 5-7, 6-8, 6-9, 7-8, 7-9, 8-9
```

The result has 10 vertices, 15 edges and seven faces. The following oriented boundaries specify the embedding, with each list read cyclically.

| Face | Oriented boundary | Length |
|---|---|---:|
| Wave $W$ | $(0,1,4,3)$ | 4 |
| Prism triangle $B$ | $(0,2,1)$ | 3 |
| Prism triangle $C$ | $(3,4,5)$ | 3 |
| Other prism face $U$ | $(1,2,6,8,7,5,4)$ | 7 |
| Other prism face $V$ | $(0,3,5,7,9,6,2)$ | 7 |
| Inserted triangle | $(6,9,8)$ | 3 |
| Inserted triangle | $(7,8,9)$ | 3 |

In order around $W$, the neighbours are $B,U,C,V$, of lengths $3,7,3,7$. The two triangles $B,C$ share no edge, so they qualify for the double merger in Theorem 2.

**$G_{12}$ (constructed backwards).** Subdivide $14$ by vertex $10$ and $03$ by vertex $11$, then add the edge $10\text{–}11$ inside $W$. The result has 12 vertices, no digons, and face lengths $4,4,3,3,3,3,8,8$. The two quadrilaterals share only $10\text{–}11$. The Theorem 1 merger across $10\text{–}11$ gives $G_{10}$ with the wave $W$ of length $4+4-4=4$.

**Double merger.** Delete $01$ and $34$, and suppress $0,1,3,4$. The threads $2\!-\!0\!-\!3\!-\!5$ and $2\!-\!1\!-\!4\!-\!5$ become two parallel edges $25$. The new wave has length $4+3+3-8=2$. $G_6$ has faces $2,5,5,3,3$.

**Wave collapse.** Reduce the digon $25$. Its external neighbours are $6$ and $7$, so it becomes the edge $67$, and the graph is $K_4$ on $\{6,7,8,9\}$.

**New wave.** The Theorem 1 merger across $67$ leaves vertices $8,9$ joined by the old edge $89$ and two new ones, giving $\Theta$.

| Move | Vertices | Active face after the move |
|---|---:|---|
| Initial merger across $10\text{–}11$ | $12\to10$ | $F_4$ |
| Double merger across $01,34$ | $10\to6$ | $F_2$ |
| Reduction of the active digon on $2,5$ | $6\to4$ | None |
| New initial merger across $67$ | $4\to2$ | The graph is $\Theta$. The algorithm stops. |

This trace shows that an active wave can become a digon before the graph reaches $\Theta$. Here its reduction leaves $K_4$, where a new wave starts. [GraphML archive accompanying the example](https://drive.google.com/file/d/1AMEwuqYY964kps_uto7tvGn3P-OJBxTw/view).

## 8. Tait-colouring reconstruction

For an application to the Four Colour Theorem, the remaining task is to lift a proper 3-edge-colouring of $\Theta$ through the inverse operations along a suitable reduction trace. The lifts must be compatible across successive stages so that they produce a Tait colouring of the original graph. Theorem 3 guarantees the structural trace. The existence of such a compatible lift remains open for this method.

## 9. Computational observations

Earlier exploratory runs reported a continuation for each of 5,674 sampled even faces. The reported counts were 5,167 selections of a unique even neighbour, 201 selections of two unique nonadjacent odd neighbours, and 306 selections of neighbours on opposite sides of a dual 2-cycle. These figures are historical and await reproduction for this version.

## References

- R. Diestel, *Graph Theory*, Chapter 4. See §4.1 for Jordan separation, §4.2 for facial cycles, and Proposition 4.6.1 for bond–cycle duality in connected plane multigraphs. [Chapter 4](https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch4.pdf).
- Related drafts on the reduction method include *Existence of a safe initial face merger*, *Even-face wave continuation via planar duality*, and *Even-face wave reduction toward Theta: the structural algorithm*.
