# Even-face wave reduction of bridgeless plane cubic multigraphs to Theta

*Version 7 · 2 December 2026*

## Abstract

Every finite, connected, loopless, bridgeless plane cubic multigraph reduces to the graph $\Theta$ of two vertices joined by three parallel edges. The reduction proceeds in waves. A wave is an even face that absorbs one even neighbour or two odd neighbours at a time, so that its length stays even, until it becomes a digon. Reducing the active digon ends the wave. The procedure stops as soon as it reaches $\Theta$. The local step rests on separation by short cycles in the plane dual.

## 1. Main theorem and reduction rules

Let $\mathcal C$ be the class of finite, connected, loopless, bridgeless cubic multigraphs embedded in the sphere. Parallel edges are distinct, and degrees count multiplicity. Every member has even order by the handshake lemma, and $\Theta$ is the only member on two vertices. The length $|F|$ of a face $F$ counts the edge occurrences on its boundary. A face of length two is a **digon**. Two faces are **neighbours** if they share an edge.

A **merger** deletes one edge, or two edges with disjoint endpoints, and then suppresses the endpoints. Suppression replaces each maximal path through the resulting degree-two vertices by a single **replacement edge** drawn along the path. A merger is **safe** if the result lies in $\mathcal C$. A **single merger** joins the two faces across the deleted edge. A **double merger** joins a face $W$ with two distinct faces across two of its boundary edges.

A **digon reduction** is a single merger across one of the edges of a digon. The **active wave** is a distinguished even face $W$. After a merger on its boundary, the new active wave is the face that contains the old interior of $W$. Reducing $W$ when it is a digon ends the wave.

**Main theorem (Reduction to Theta).** The procedure below reaches $\Theta$ from every $G\in\mathcal C$ for every sequence of choices it allows. It takes at most $(|V(G)|-2)/2$ moves.

Start with no active face, and stop as soon as the graph is $\Theta$.

1. With no active face, reduce any digon. When the graph is digon-free, make a single merger across an edge that lies in no two-edge cut and whose two incident faces have lengths of the same parity. Make the merged face active (Theorem 5).
2. With an active digon, reduce it and clear the active face.
3. With an active face $W$ of length at least four, make one of the following mergers and keep the merged face active (Theorem 7).

   - Absorb an even neighbour that shares exactly one edge with $W$.
   - Absorb two distinct odd neighbours that each share exactly one edge with $W$ and share no edge with one another.

## 2. Faces and safe mergers

### Lemma 1 (Faces, corners and parallel edges)

Let $G\in\mathcal C$.

1. Each edge has two distinct incident faces, and each facial boundary is a cycle, possibly of length two.
2. The three corners at a vertex lie in three distinct faces. Two faces that meet at a vertex share the edge between their corners there.
3. If $G\ne\Theta$, any two parallel edges bound a digon. Hence a digon-free member of $\mathcal C$ is simple.

*Proof.* Every edge lies on a cycle because $G$ is bridgeless. This cycle is a Jordan curve, and the two sides of the edge lie in different regions of it, hence in different faces. Two corners at a cubic vertex are separated by an edge at that vertex, so they lie in different faces, and these faces share that edge. In a connected plane graph each face has a single boundary walk, which passes through each corner of the face once. A vertex repeated on the walk would carry two corners of the same face. The walk is therefore a cycle.

For part 3, let $x,y$ be joined by parallel edges. They are joined by exactly two, since three would form a component equal to $\Theta$. Thus $x$ and $y$ each have one further edge, and these two edges are distinct. Each of them enters one side of the closed curve formed by the parallel pair. An edge that entered a side alone would be the only connection between the vertices on that side and the rest of the graph, so it would be a bridge. Both edges therefore enter the same side. By connectivity the other side contains no vertex or edge, so it is a digon. $\square$

### Lemma 2 (Suppression and face lengths)

Let $W$ be a face of $G\in\mathcal C$ and let $k\in\{1,2\}$. Let $B_1,\ldots,B_k$ be distinct neighbours of $W$ such that each $B_j$ shares exactly one edge $e_j$ with $W$, and such that $B_1,B_2$ share no edge when $k=2$. Suppose that deleting $e_1,\ldots,e_k$ leaves a connected bridgeless graph with a vertex of degree three. Then suppression yields a graph in $\mathcal C$ with $2k$ fewer vertices. Its merged face has length

$$
|W|+\sum_{j=1}^k |B_j|-4k ,
$$

and every other face loses one boundary occurrence for each suppressed vertex on it.

*Proof.* By Lemma 1, $W$ and $B_j$ meet only along $e_j$, and when $k=2$ the faces $B_1,B_2$ are vertex-disjoint. Hence the selected edges have disjoint endpoints, and deletion creates exactly $2k$ vertices of degree two.

The graph after deletion is connected and has a vertex of degree three, so every maximal path through degree-two vertices ends at vertices of degree three. The two ends are distinct. A path returning to its starting vertex would close a cycle attached to the rest of the graph only by the third edge of that vertex, which would then be a bridge. Replacing each path by one edge drawn along it gives a loopless cubic plane graph with the same connectivity and the same faces. Every cycle through an edge of a path traverses the whole path, so every replacement edge lies on a cycle, and the result is bridgeless.

Deleting an edge whose two sides lie in distinct faces merges these faces into one face, whose length is the sum of their lengths minus two. Deleting $e_1$ merges $W$ and $B_1$. If $k=2$, the edge $e_2$ then separates the merged face from $B_2$, and deleting it merges them. At this stage the merged face has length $|W|+\sum_j|B_j|-2k$.

At an endpoint of $e_j$, one corner now belongs to the merged face. The other belongs to the third face at that vertex, which differs from $W$ and $B_j$ by Lemma 1 and, when $k=2$, from $B_{3-j}$ by vertex-disjointness. Suppressing a degree-two vertex removes one boundary occurrence from each of its two faces. The merged face therefore loses $2k$ further occurrences, and every other face loses one for each suppressed vertex on it. $\square$

### Lemma 3 (The dual test for deletion)

Let $D=G^*$ be the plane dual, drawn so that each dual edge $e^*$ crosses its primal edge $e$ once and meets no other primal edge. For a set $X$ of primal edges write $X^*=\{e^*:e\in X\}$. The graph $G-X$ is connected and bridgeless exactly when each cycle of $D$, including each cycle of length two, contains at least two edges outside $X^*$.

*Proof.* Write $\delta(S)$ for the set of edges between a vertex set $S$ and its complement. The graph $G-X$ is connected and bridgeless exactly when $|\delta(S)\setminus X|\ge2$ for every nonempty proper vertex set $S$.

A dual cycle is a Jordan curve. Each primal edge it crosses has its endpoints on opposite sides, so the curve separates the primal vertices into two nonempty sets, and the primal edges it crosses form exactly the cut between them. Conversely, the duals of the edges of a nonempty cut form a nonempty subgraph with even degree at every dual vertex, because a walk around the corresponding face crosses between the shores an even number of times. Such a subgraph contains a cycle. Hence a cut with at most one edge outside $X$ yields a dual cycle with at most one edge outside $X^*$, and conversely. $\square$ [Diestel, *Graph Theory*, §4.6](https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch4.pdf).

### Lemma 4 (Single and double mergers)

1. Deleting an edge $e$ leaves a connected bridgeless graph exactly when the two faces at $e$ share only $e$. Equivalently, $e$ lies in no cut of two edges. If moreover $G\ne\Theta$, the single merger across $e$ is safe.
2. Let $e,f$ be edges of a face $W$, with distinct faces $B,C$ across them. Deleting both leaves a connected bridgeless graph exactly when $B$ shares only $e$ with $W$, $C$ shares only $f$ with $W$, and $B,C$ share no edge. Under these conditions the double merger is safe if $G$ has at least six vertices. It is then the composition of two safe single mergers, in either order.

*Proof.* The dual has no loops by Lemma 1. By Lemma 3, a deletion fails to preserve connectivity and bridgelessness exactly when a dual cycle has at most one edge outside the duals of the deleted edges. For one deletion, such a cycle has length two. It consists of $e^*$ and a parallel dual edge, which corresponds to a second edge shared by the two faces at $e$. The primal edges of this cycle form a cut of two edges containing $e$. Conversely, the duals of a cut of two edges form a nonempty even subgraph without loops, which is a cycle of length two. When $G\ne\Theta$, deletion leaves at least two vertices of degree three, and Lemma 2 applies.

For two deletions, a dual cycle with at most one edge outside $\{e^*,f^*\}$ has length two or three. A cycle of length two cannot consist of $e^*$ and $f^*$, whose far ends $B,C$ differ. It therefore pairs a selected dual edge with an edge parallel to it, and the first two conditions exclude exactly these cycles. Let $w$ be the dual vertex of $W$. A cycle of length three must contain $e^*=wB$, $f^*=wC$ and an edge between $B$ and $C$. It exists exactly when $B$ and $C$ share an edge. Under the three conditions, $B$ and $C$ are vertex-disjoint by Lemma 1, so the four endpoints of $e,f$ are distinct. At least two vertices of degree three survive when $G$ has at least six vertices, and Lemma 2 applies.

For the factorisation, first merge $W$ and $B$ across $e$, which is safe by part 1. The suppressed vertices are the endpoints of $e$. They lie on $B$ and hence not on $C$, so every replacement edge created by this merger misses the boundary of $C$. The edge $f$ survives, and it is still the only edge that $C$ shares with the enlarged face. The intermediate graph has at least four vertices, so the second single merger is safe by part 1. The two steps delete the same edges and suppress the same vertices as the double merger. The same argument applies in the other order. $\square$

## 3. Existence of the prescribed moves

### Digon reduction

Let $G\ne\Theta$ have a digon $D$ on vertices $u,v$. By Lemma 1 the faces $P,Q$ across the two edges of $D$ are distinct, and $D$ shares only one edge with each of them. Deleting either edge of $D$ is therefore a safe single merger by Lemma 4. The other edge of $D$ and the two edges leaving $u,v$ form one path, which becomes a single replacement edge. The two vertices of $D$ disappear, $P$ and $Q$ each become two edges shorter by Lemma 2, and every other face keeps its length. In particular every surviving face keeps its parity. Two digons are never neighbours in $G\ne\Theta$, since that would require three parallel edges.

### Theorem 5 (Initial merger)

Every digon-free $G\in\mathcal C$ has an edge that lies in no cut of two edges and whose two faces have lengths of the same parity. The single merger across this edge is safe and creates an even face.

*Proof.* If $G$ has a cut of two edges, choose a smallest shore $S$ among both shores of all such cuts. Counting degrees gives $3|S|=2|E(G[S])|+2$, so $|S|$ is even. A shore of two vertices would contain two parallel edges, which bound a digon by Lemma 1. Hence $|S|\ge4$.

No edge inside $S$ lies in a cut of two edges. Suppose an edge inside $S$ lies in such a cut $\delta(T)$, where the shore $T$ is chosen to avoid a fixed vertex outside $S$. The edge has exactly one end in $T$, so $S\cap T$ is a nonempty proper subset of $S$, and $S\cup T$ is a proper subset of the vertex set. Counting the edges of each cut gives

$$
|\delta(S\cap T)|+|\delta(S\cup T)|+2\,e(S\setminus T,\,T\setminus S)
=|\delta(S)|+|\delta(T)|=4 ,
$$

where $e(\cdot,\cdot)$ counts the edges between two sets. Each cut on the left has at least two edges because $G$ is connected and bridgeless. Thus $S\cap T$ is a shore of a cut of two edges and is smaller than $S$, a contradiction.

Only two edges leave $S$, so some vertex of $S$ has all three of its edges inside $S$. If $G$ has no cut of two edges, any vertex will do. Two of the three faces at the chosen vertex have lengths of the same parity, and by Lemma 1 they share an edge there. This edge lies in no cut of two edges, so the single merger across it is safe by Lemma 4. Its new face has length equal to the sum of their lengths minus four. $\square$

### Lemma 6 (Two nonadjacent neighbours with unique incidences)

Every face $W$ of length at least four has two distinct neighbours that each share exactly one edge with $W$ and share no edge with one another.

*Proof.* Let $w$ be the dual vertex of $W$. List the dual edges at $w$ in cyclic order as $\varepsilon_1,\ldots,\varepsilon_L$, and let $A_i$ be the far end of $\varepsilon_i$. Consecutive entries differ, because at the corresponding primal vertex the two corners other than the corner of $W$ lie in different faces. An entry is **unique** if it occurs once in the list, which means that its face shares exactly one edge with $W$.

*Separation principle.* Let a cycle $Z$ of $D$ pass through $w$ along two of the edges at $w$. These edges split a small disc around $w$ into two sectors. An edge of a plane graph meets other edges only at common ends, so any other edge at $w$ whose far end lies off $Z$ meets $Z$ only at $w$. Apart from $w$ it runs inside the region of $Z$ into which it leaves $w$. Hence the far ends of two such edges leaving $w$ into opposite sectors are distinct and nonadjacent in $D$.

Suppose first that some entry repeats, say $A_i=A_j$ with $i\ne j$. Then $\varepsilon_i,\varepsilon_j$ form a cycle of length two. Among the pairs of positions $k,l$ in the closed cyclic interval from $i$ to $j$ with $A_k=A_l$, choose one with the fewest positions between them. The open interval between $k$ and $l$ is nonempty because consecutive entries differ. By minimality its entries are pairwise distinct and all differ from $A_k$. By the separation principle for the cycle $\varepsilon_k\cup\varepsilon_l$, every occurrence of each of these entries lies in this open interval. Each of them is therefore unique, and it lies strictly between $i$ and $j$. The same argument on the closed interval from $j$ to $i$ gives a unique entry strictly between $j$ and $i$. Neither unique entry equals $A_i$, so the separation principle for $\varepsilon_i\cup\varepsilon_j$ shows that the two are distinct and nonadjacent.

Suppose now that every entry is unique, and take four consecutive positions $1,2,3,4$. If $A_1$ and $A_3$ are nonadjacent, use them. Otherwise an edge between them closes a cycle of length three with $\varepsilon_1,\varepsilon_3$. The edges $\varepsilon_2,\varepsilon_4$ leave $w$ into opposite sectors, and their far ends lie off this cycle. By the separation principle $A_2$ and $A_4$ are nonadjacent. $\square$

### Theorem 7 (Wave continuation)

Let $W$ be a face of even length $L\ge4$ in $G\in\mathcal C$. Then $G$ has a safe single merger of $W$ with an even neighbour, or a safe double merger of $W$ with two odd neighbours. In either case the merged face has even length at least two.

*Proof.* Since $L\ge4$, the graph is not $\Theta$. Suppose an even neighbour $B$ shares exactly one edge with $W$. Lemma 4 gives a safe single merger, whose new face has length $L+|B|-4$. This length is even, and it is at least two because $L\ge4$ and $|B|\ge2$.

Otherwise every neighbour that shares exactly one edge with $W$ is odd. Lemma 6 gives two such neighbours $B,C$ that share no edge with one another. Their boundaries are vertex-disjoint by Lemma 1, and each has length at least three, so $G$ has at least six vertices. Lemma 4 gives a safe double merger, whose new face has even length $L+|B|+|C|-8\ge2$. $\square$

A digon that is a neighbour of $W$ is always eligible as an even neighbour. Absorbing it performs a digon reduction and continues the wave with length $L-2$.

## 4. Proof of the main theorem

*Proof.* Every state other than $\Theta$ has a move, by the digon reduction or by Theorems 5 and 7. Each move keeps the graph in $\mathcal C$, keeps any active face even, and removes two or four vertices. Hence there are at most $(|V(G)|-2)/2$ moves. The procedure can stop only at $\Theta$, so it reaches $\Theta$ for every sequence of choices that the rules allow. $\square$

The same descent also allows reductions of nonactive digons during a wave. The vertices suppressed by such a reduction lie only on the digon and on its two neighbours. The length of the active face therefore changes by zero or two, and an active digon is never affected, because two digons are never neighbours.

## 5. Worked reduction to Theta

Start with the triangular prism on triangles $(0,1,2)$ and $(3,4,5)$ and rungs $03,14,25$. Here $ij$ denotes an edge with endpoints $i,j$. Replace rung $25$ with the edges $26,57,68,69,78,79,89$. The resulting graph $G_{10}$ has the following oriented face cycles, with each boundary read cyclically.

| Face | Boundary |
|---|---|
| $W$ | $(0,1,4,3)$ |
| $B$ | $(0,2,1)$ |
| $C$ | $(3,4,5)$ |
| $U$ | $(1,2,6,8,7,5,4)$ |
| $V$ | $(0,3,5,7,9,6,2)$ |
| | $(6,9,8)$ |
| | $(7,8,9)$ |

Construct the input $G_{12}$ by subdividing $14$ at vertex $10$ and $03$ at vertex $11$, and then adding the edge $10\!-\!11$ inside $W$. The two quadrilaterals $(0,1,10,11)$ and $(11,10,4,3)$ share only this edge. The following run starts by merging them.

| Move | Vertices | Result |
|---|---|---|
| Single merger across $10\!-\!11$ | $12\to10$ | The active face is $W$, of length four. |
| Double merger across $01,34$ | $10\to6$ | The active face is the digon on $2,5$. |
| Reduction of the active digon | $6\to4$ | The graph is $K_4$ on $\{6,7,8,9\}$, and the wave ends. |
| Single merger across $67$ | $4\to2$ | The graph is $\Theta$. |

Around $W$ the neighbours are $B,U,C,V$, of lengths $3,7,3,7$. No even neighbour exists, and the triangles $B,C$ are vertex-disjoint. The double merger turns the paths $2\!-\!0\!-\!3\!-\!5$ and $2\!-\!1\!-\!4\!-\!5$ into the two parallel edges of the active digon. Reducing that digon replaces the path $6\!-\!2\!-\!5\!-\!7$ by the edge $67$. The two triangles at $67$ give the final merger.

## 6. Why the hypotheses are needed

### The order bound for double mergers

The order bound in Lemma 4(2) is needed. Take two digons, on $a,b$ and on $c,d$, and join them by the edges $ac$ and $bd$. The quadrilateral between the digons shares one edge with each of them, and deleting these two edges leaves a four-cycle whose vertices all have degree two.

### The digon-free hypothesis for starting a wave

The digon-free hypothesis in Theorem 5 is needed. Replace each edge $uv$ of a plane $K_4$ by the path $u-x\rightrightarrows y-v$, with two parallel edges between the new vertices $x,y$. The result lies in $\mathcal C$, since each attachment edge lies on a cycle inherited from $K_4$ and the parallel edges lie on a digon. Each face of $K_4$ becomes a face of length nine, because its three sides become paths of three edges, and the six other faces are digons. An edge between two faces of length nine is an attachment edge $ux$ or $yv$, and $\{ux,yv\}$ is a cut. Every other edge separates a digon from a face of length nine. No edge therefore has the property of Theorem 5.
