# Even-face wave reduction of bridgeless plane cubic multigraphs to Theta

*Version 5 · 2 December 2026*

## Open problems

| Problem | Status |
|---|---|
| **Reconstruction.** For every $G\in\mathcal C$, choose a run of Theorem 8 along which Kempe switches and two-colour lifts carry a Tait colouring of $\Theta$ back to $G$. | Open. A solution would be a new proof of the Four-Colour Theorem. Runs made only of unconditional moves already succeed (Corollary 12). |
| **Moves outside Corollary 12.** Characterise which Tait colourings of the reduced graph admit a two-colour lift through such a move, allowing Kempe switches before the lift. | Open in general. The dodecahedron requires a first merger outside the corollary's sufficient conditions (Remark after Corollary 12). The merger in Proposition 13 has no two-colour lift from any Tait colouring, even after Kempe switches. Its input graph also admits unconditional alternatives. |

## Abstract

Every finite, connected, loopless, bridgeless plane cubic multigraph reduces to the graph $\Theta$ of two vertices joined by three parallel edges. The reduction proceeds in waves. A wave is an even face that absorbs one even neighbour or two odd neighbours at a time, so that its length stays even, until it becomes a digon. Reducing that digon ends the wave, and a new wave starts unless the graph is already $\Theta$. The local step rests on separation by short cycles in the plane dual.

For the reverse direction, a parity criterion characterises when a Tait colouring lifts through a merger by exchanging a single pair of colours. Combined with the parity of edge cuts and at most one Kempe switch, it lifts every colouring through digon reductions, through single mergers across an edge on a cycle of length at most four, and through every continuation of a quadrilateral wave. An allowed merger between two hexagons, built from Tilley's work on Kempe-locking configurations, has no such lift from any colouring of the reduced graph.

## 1. Safe mergers

Let $\mathcal C$ be the class of finite, connected, loopless, bridgeless cubic multigraphs embedded in the sphere. Parallel edges are distinct, and degrees count multiplicity. Every member has even order by the handshake lemma, and $\Theta$ is the only member on two vertices. The length $|F|$ of a face $F$ counts the edge occurrences on its boundary. A face of length two is a **digon**. Two faces are **neighbours** if they share an edge.

A **merger** deletes one edge, or two edges with disjoint endpoints, and then suppresses the endpoints. Suppression replaces each maximal path through the resulting degree-two vertices by a single **replacement edge** drawn along the path. A merger is **safe** if the result lies in $\mathcal C$. A **single merger** joins the two faces across the deleted edge. A **double merger** joins a face $W$ with two distinct faces across two of its boundary edges.

### Lemma 1 (Faces, corners and parallel edges)

Let $G\in\mathcal C$.

1. Each edge has two distinct incident faces, and each facial boundary is a cycle, possibly of length two.
2. The three corners at a vertex lie in three distinct faces. Two faces that meet at a vertex share the edge between their corners there.
3. If $G\ne\Theta$, any two parallel edges bound a digon. Hence a digon-free member of $\mathcal C$ is simple.

*Proof.* Every edge lies on a cycle because $G$ is bridgeless. This cycle is a Jordan curve, and the two sides of the edge lie in different regions of it, hence in different faces. Two corners at a cubic vertex are separated by an edge at that vertex, so they lie in different faces, and these faces share that edge. In a connected plane graph each face has a single boundary walk, which passes through each corner of the face once. A vertex repeated on the walk would carry two corners of the same face. The walk is therefore a cycle.

For part 3, let $x,y$ be joined by parallel edges. They are joined by exactly two, since three would form a component equal to $\Theta$. Thus $x$ and $y$ each have one further edge, and these two edges are distinct. Each of them enters one side of the closed curve formed by the parallel pair. An edge that entered a side alone would be the only connection between the vertices on that side and the rest of the graph, so it would be a bridge. Both edges therefore enter the same side. By connectivity the other side contains no vertex or edge, so it is a digon. $\square$

### Lemma 2 (The dual test for deletion)

Let $D=G^*$ be the plane dual, drawn so that each dual edge $e^*$ crosses its primal edge $e$ once and meets no other primal edge. For a set $X$ of primal edges write $X^*=\{e^*:e\in X\}$. The graph $G-X$ is connected and bridgeless exactly when each cycle of $D$, including each cycle of length two, contains at least two edges outside $X^*$.

*Proof.* Write $\delta(S)$ for the set of edges between a vertex set $S$ and its complement. The graph $G-X$ is connected and bridgeless exactly when $|\delta(S)\setminus X|\ge2$ for every nonempty proper vertex set $S$.

A dual cycle is a Jordan curve. Each primal edge it crosses has its endpoints on opposite sides, so the curve separates the primal vertices into two nonempty sets, and the primal edges it crosses form exactly the cut between them. Conversely, the duals of the edges of a nonempty cut form a nonempty subgraph with even degree at every dual vertex, because a walk around the corresponding face crosses between the shores an even number of times. Such a subgraph contains a cycle. Hence a cut with at most one edge outside $X$ yields a dual cycle with at most one edge outside $X^*$, and conversely. $\square$ [Diestel, *Graph Theory*, §4.6](https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch4.pdf).

### Lemma 3 (Suppression and face lengths)

Let $W$ be a face of $G\in\mathcal C$ and let $k\in\{1,2\}$. Let $B_1,\ldots,B_k$ be distinct neighbours of $W$ such that each $B_j$ shares exactly one edge $e_j$ with $W$, and such that $B_1,B_2$ share no edge when $k=2$. Suppose that deleting $e_1,\ldots,e_k$ leaves a connected bridgeless graph with a vertex of degree three. Then suppression yields a graph in $\mathcal C$ with $2k$ fewer vertices. Its merged face has length

$$
|W|+\sum_{j=1}^k |B_j|-4k ,
$$

and every other face loses one boundary occurrence for each suppressed vertex on it.

*Proof.* By Lemma 1, $W$ and $B_j$ meet only along $e_j$, and when $k=2$ the faces $B_1,B_2$ are vertex-disjoint. Hence the selected edges have disjoint endpoints, and deletion creates exactly $2k$ vertices of degree two.

The graph after deletion is connected and has a vertex of degree three, so every maximal path through degree-two vertices ends at vertices of degree three. The two ends are distinct. A path returning to its starting vertex would close a cycle attached to the rest of the graph only by the third edge of that vertex, which would then be a bridge. Replacing each path by one edge drawn along it gives a loopless cubic plane graph with the same connectivity and the same faces. Every cycle through an edge of a path traverses the whole path, so every replacement edge lies on a cycle, and the result is bridgeless.

Deleting an edge whose two sides lie in distinct faces merges these faces into one face, whose length is the sum of their lengths minus two. Deleting $e_1$ merges $W$ and $B_1$. If $k=2$, the edge $e_2$ then separates the merged face from $B_2$, and deleting it merges them. At this stage the merged face has length $|W|+\sum_j|B_j|-2k$.

At an endpoint of $e_j$, one corner now belongs to the merged face. The other belongs to the third face at that vertex, which differs from $W$ and $B_j$ by Lemma 1 and, when $k=2$, from $B_{3-j}$ by vertex-disjointness. Suppressing a degree-two vertex removes one boundary occurrence from each of its two faces. The merged face therefore loses $2k$ further occurrences, and every other face loses one for each suppressed vertex on it. $\square$

### Lemma 4 (Single and double mergers)

1. Deleting an edge $e$ leaves a connected bridgeless graph exactly when the two faces at $e$ share only $e$. Equivalently, $e$ lies in no cut of two edges. If moreover $G\ne\Theta$, the single merger across $e$ is safe.
2. Let $e,f$ be edges of a face $W$, with distinct faces $B,C$ across them. Deleting both leaves a connected bridgeless graph exactly when $B$ shares only $e$ with $W$, $C$ shares only $f$ with $W$, and $B,C$ share no edge. Under these conditions the double merger is safe if $G$ has at least six vertices. It is then the composition of two safe single mergers, in either order.

*Proof.* The dual has no loops by Lemma 1. For one deletion, a dual cycle with at most one edge outside $\{e^*\}$ has length two. It consists of $e^*$ and a parallel dual edge, which corresponds to a second edge shared by the two faces at $e$. The primal edges of this cycle form a cut of two edges containing $e$. Conversely, the duals of a cut of two edges form a nonempty even subgraph without loops, which is a cycle of length two. When $G\ne\Theta$, deletion leaves at least two vertices of degree three, and Lemma 3 applies.

For two deletions, a dual cycle with at most one edge outside $\{e^*,f^*\}$ has length two or three. A cycle of length two cannot consist of $e^*$ and $f^*$, whose far ends $B,C$ differ. It therefore pairs a selected dual edge with an edge parallel to it, and the first two conditions exclude exactly these cycles. Let $w$ be the dual vertex of $W$. A cycle of length three must contain $e^*=wB$, $f^*=wC$ and an edge between $B$ and $C$. It exists exactly when $B$ and $C$ share an edge. Under the three conditions, $B$ and $C$ are vertex-disjoint by Lemma 1, so the four endpoints of $e,f$ are distinct. At least two vertices of degree three survive when $G$ has at least six vertices, and Lemma 3 applies.

For the factorisation, first merge $W$ and $B$ across $e$, which is safe by part 1. The suppressed vertices are the endpoints of $e$. They lie on $B$ and hence not on $C$, so every replacement edge created by this merger misses the boundary of $C$. The edge $f$ survives, and it is still the only edge that $C$ shares with the enlarged face. The intermediate graph has at least four vertices, so the second single merger is safe by part 1. The two steps delete the same edges and suppress the same vertices as the double merger. The same argument applies in the other order. $\square$

The bound on the order is needed. Take two digons, on $a,b$ and on $c,d$, and join them by the edges $ac$ and $bd$. The quadrilateral between the digons shares one edge with each of them, and deleting these two edges leaves a four-cycle whose vertices all have degree two.

### Digon reduction

Let $G\ne\Theta$ have a digon $D$ on vertices $u,v$. By Lemma 1 the faces $P,Q$ across the two edges of $D$ are distinct, and $D$ shares only one edge with each of them. Deleting either edge of $D$ is therefore a safe single merger by Lemma 4. The other edge of $D$ and the two edges leaving $u,v$ form one path, which becomes a single replacement edge. The two vertices of $D$ disappear, $P$ and $Q$ each become two edges shorter by Lemma 3, and every other face keeps its length. In particular every surviving face keeps its parity. Two digons are never neighbours in $G\ne\Theta$, since that would require three parallel edges.

## 2. Starting a wave

**Theorem 5 (Initial merger).** Every digon-free $G\in\mathcal C$ has an edge that lies in no cut of two edges and whose two faces have lengths of the same parity. The single merger across this edge is safe and creates an even face.

*Proof.* If $G$ has a cut of two edges, choose a smallest shore $S$ among both shores of all such cuts. Counting degrees gives $3|S|=2|E(G[S])|+2$, so $|S|$ is even. A shore of two vertices would contain two parallel edges, which bound a digon by Lemma 1. Hence $|S|\ge4$.

No edge inside $S$ lies in a cut of two edges. Suppose an edge inside $S$ lies in such a cut $\delta(T)$, where the shore $T$ is chosen to avoid a fixed vertex outside $S$. The edge has exactly one end in $T$, so $S\cap T$ is a nonempty proper subset of $S$, and $S\cup T$ is a proper subset of the vertex set. Counting the edges of each cut gives

$$
|\delta(S\cap T)|+|\delta(S\cup T)|+2\,e(S\setminus T,\,T\setminus S)
=|\delta(S)|+|\delta(T)|=4 ,
$$

where $e(\cdot,\cdot)$ counts the edges between two sets. Each cut on the left has at least two edges because $G$ is connected and bridgeless. Thus $S\cap T$ is a shore of a cut of two edges and is smaller than $S$, a contradiction.

Only two edges leave $S$, so some vertex of $S$ has all three of its edges inside $S$. If $G$ has no cut of two edges, any vertex will do. Two of the three faces at the chosen vertex have lengths of the same parity, and by Lemma 1 they share an edge there. This edge lies in no cut of two edges, so the single merger across it is safe by Lemma 4. Its new face has length equal to the sum of their lengths minus four. $\square$

The digon-free hypothesis is needed. Replace each edge $uv$ of a plane $K_4$ by the path $u-x\rightrightarrows y-v$, with two parallel edges between the new vertices $x,y$. The result lies in $\mathcal C$, since each attachment edge lies on a cycle inherited from $K_4$ and the parallel edges lie on a digon. Each face of $K_4$ becomes a face of length nine, because its three sides become paths of three edges, and the six other faces are digons. An edge between two faces of length nine is an attachment edge $ux$ or $yv$, and $\{ux,yv\}$ is a cut. Every other edge separates a digon from a face of length nine. No edge therefore has the property of Theorem 5.

## 3. Continuing a wave and reaching Theta

The **active wave** is a distinguished even face $W$. After a merger on its boundary, the new active wave is the face that contains the old interior of $W$. Reducing $W$ when it is a digon ends the wave.

### Lemma 6 (Two nonadjacent neighbours with unique incidences)

Every face $W$ of length at least four has two distinct neighbours that each share exactly one edge with $W$ and share no edge with one another.

*Proof.* Let $w$ be the dual vertex of $W$. List the dual edges at $w$ in cyclic order as $\varepsilon_1,\ldots,\varepsilon_L$, and let $A_i$ be the far end of $\varepsilon_i$. Consecutive entries differ, because at the corresponding primal vertex the two corners other than the corner of $W$ lie in different faces. An entry is **unique** if it occurs once in the list, which means that its face shares exactly one edge with $W$.

*Separation principle.* Let a cycle $Z$ of $D$ pass through $w$ along two of the edges at $w$. These edges split a small disc around $w$ into two sectors. An edge of a plane graph meets other edges only at common ends, so any other edge at $w$ whose far end lies off $Z$ meets $Z$ only at $w$. Apart from $w$ it runs inside the region of $Z$ into which it leaves $w$. Hence the far ends of two such edges leaving $w$ into opposite sectors are distinct and nonadjacent in $D$.

Suppose first that some entry repeats, say $A_i=A_j$ with $i\ne j$. Then $\varepsilon_i,\varepsilon_j$ form a cycle of length two. Among the pairs of positions $k,l$ in the closed cyclic interval from $i$ to $j$ with $A_k=A_l$, choose one with the fewest positions between them. The open interval between $k$ and $l$ is nonempty because consecutive entries differ. By minimality its entries are pairwise distinct and all differ from $A_k$. By the separation principle for the cycle $\varepsilon_k\cup\varepsilon_l$, every occurrence of each of these entries lies in this open interval. Each of them is therefore unique, and it lies strictly between $i$ and $j$. The same argument on the closed interval from $j$ to $i$ gives a unique entry strictly between $j$ and $i$. Neither unique entry equals $A_i$, so the separation principle for $\varepsilon_i\cup\varepsilon_j$ shows that the two are distinct and nonadjacent.

Suppose now that every entry is unique, and take four consecutive positions $1,2,3,4$. If $A_1$ and $A_3$ are nonadjacent, use them. Otherwise an edge between them closes a cycle of length three with $\varepsilon_1,\varepsilon_3$. The edges $\varepsilon_2,\varepsilon_4$ leave $w$ into opposite sectors, and their far ends lie off this cycle. By the separation principle $A_2$ and $A_4$ are nonadjacent. $\square$

**Theorem 7 (Wave continuation).** Let $W$ be a face of even length $L\ge4$ in $G\in\mathcal C$. Then $G$ has a safe single merger of $W$ with an even neighbour, or a safe double merger of $W$ with two odd neighbours. In either case the merged face has even length at least two.

*Proof.* Since $L\ge4$, the graph is not $\Theta$. Suppose an even neighbour $B$ shares exactly one edge with $W$. Lemma 4 gives a safe single merger, whose new face has length $L+|B|-4$. This length is even, and it is at least two because $L\ge4$ and $|B|\ge2$.

Otherwise every neighbour that shares exactly one edge with $W$ is odd. Lemma 6 gives two such neighbours $B,C$ that share no edge with one another. Their boundaries are vertex-disjoint by Lemma 1, and each has length at least three, so $G$ has at least six vertices. Lemma 4 gives a safe double merger, whose new face has even length $L+|B|+|C|-8\ge2$. $\square$

A digon that is a neighbour of $W$ is always eligible as an even neighbour. Absorbing it performs a digon reduction and continues the wave with length $L-2$.

**Theorem 8 (Reduction to Theta).** The following procedure reaches $\Theta$ from every $G\in\mathcal C$. Start with no active face, and stop as soon as the graph is $\Theta$.

1. With no active face, reduce any digon. When the graph is digon-free, perform a merger given by Theorem 5 and make the merged face active.
2. With an active digon, reduce it and clear the active face.
3. With an active face of length at least four, perform a merger given by Theorem 7 and make the merged face active.

*Proof.* Every state other than $\Theta$ has a move, by the digon reduction or by Theorems 5 and 7. Each move keeps the graph in $\mathcal C$, keeps any active face even, and removes two or four vertices. Hence there are at most $(|V(G)|-2)/2$ moves. The procedure can stop only at $\Theta$, so it reaches $\Theta$ for every sequence of choices that the rules allow. $\square$

The same descent also allows reductions of nonactive digons during a wave. The vertices suppressed by such a reduction lie only on the digon and on its two neighbours. The length of the active face therefore changes by zero or two, and an active digon is never affected, because two digons are never neighbours.

## 4. When a Tait colouring lifts

A **Tait colouring** gives each edge one of three colours so that the three edges at every vertex have distinct colours. Each colour class is then a perfect matching, and the edges of any two colours form disjoint cycles, the **two-colour cycles**. Exchanging the two colours on one such cycle is a **Kempe switch**, and it gives another Tait colouring. The statement that every graph in $\mathcal C$ has a Tait colouring is Tait's reformulation of the Four-Colour Theorem. [Robertson, Sanders, Seymour and Thomas, *The Four Color Theorem*](https://thomas.math.gatech.edu/FC/fourcolor.html). The graph $\Theta$ has a Tait colouring that is unique up to the names of the colours.

The **reconstruction** runs a reduction trace backwards. At each inverse step the reduced graph $H$ carries a Tait colouring. This colouring may first be changed by Kempe switches in $H$, and it must then be extended to the larger graph $G$.

Let $X$ be the set of edges deleted by a safe merger from $G$ to $H$. Give each edge of $G-X$ the colour of the replacement edge whose path contains it. This is the **expanded colouring**. The endpoints of $X$ are the **marks**. Let $a,b,c$ be the three colours in some order. An **$(a,b)$-lift** is a Tait colouring of $G$ in which every edge of $X$ has colour $c$ and every other edge keeps its expanded colour or has it exchanged between $a$ and $b$. A **two-colour lift** is an $(a,b)$-lift for some choice of $a,b$.

### Proposition 9 (Parity criterion)

An $(a,b)$-lift exists exactly when both of the following conditions hold.

1. No replacement edge whose path contains a mark has colour $c$.
2. Every two-colour cycle of $H$ with colours $a,b$ contains, after expansion, an even number of marks.

*Proof.* In an $(a,b)$-lift every vertex of $H$ keeps its edge of colour $c$, so either both of its edges of colours $a,b$ change or neither does. At a mark the deleted edge has colour $c$, while the two other edges have the same expanded colour. That colour must be $a$ or $b$, which is condition 1, and exactly one of the two edges changes. Under condition 1 the edges of $G-X$ with expanded colours $a,b$ form disjoint cycles, namely the expansions of the two-colour cycles of $H$ with colours $a,b$. Around each of them the changed edges alternate with the unchanged ones exactly at the marks, so each contains an even number of marks.

Conversely, pair consecutive marks around each expanded cycle, starting at any mark, and exchange $a$ and $b$ on the arc from the first to the second mark of each pair. Each mark then has exactly one changed edge, and each other vertex has both or neither. Giving the edges of $X$ colour $c$ completes a Tait colouring of $G$. $\square$

### Lemma 10 (Single mergers)

Let a safe single merger delete $e=xy$, where both faces at $e$ have length at least three. Let $p$ and $q$ be the replacement edges whose paths pass through $x$ and $y$.

1. The edges $p,q$ are distinct. A Tait colouring of $H$ has a two-colour lift exactly when $p$ and $q$ lie on a common two-colour cycle.
2. If $p$ and $q$ lie in a common edge cut of $H$ with at most three edges, they lie on a common two-colour cycle in every Tait colouring of $H$.
3. If an edge $r\notin\{p,q\}$ of $H$ joins an endpoint of $p$ to an endpoint of $q$, at most one Kempe switch in $H$ puts $p$ and $q$ on a common two-colour cycle.

Part 2 applies when $e$ lies on a triangle of $G$, and part 3 applies when $e$ lies on a cycle of length four in $G$. In particular, the merger lifts every Tait colouring of $H$ when one of its two faces has length three or four.

*Proof.* 1. If $p=q$, then $x$ and $y$ lie on one path. The edge of that path between them is parallel to $e$, so it bounds a digon with $e$ by Lemma 1, contrary to the face lengths. The marks are $x$ on $p$ and $y$ on $q$. By Proposition 9, an $(a,b)$-lift exists exactly when $p,q$ have colours in $\{a,b\}$ and lie on one cycle of colours $a,b$, which then carries both marks.

2. Let $\delta(S)$ be the cut. Each colour class is a perfect matching of $H$, so it meets $\delta(S)$ in a number of edges with the parity of $|S|$. If the cut has two edges, these numbers are all even, so $p$ and $q$ have a common colour $\alpha$. Choose any other colour $\beta$. If the cut has three edges, the three numbers have the same parity and sum to three, so each equals one and the cut edges have three distinct colours. Let $\alpha,\beta$ be the colours of $p,q$. In both cases the cycle of colours $\alpha,\beta$ through $p$ crosses the cut an even number of times, using only cut edges of colours $\alpha,\beta$. The only such edges are $p$ and $q$, so the cycle contains $q$.

3. Let $r$ join the end $t$ of $p$ to the end $z$ of $q$. If $p$ and $q$ have a common colour $\alpha$, let $\beta\ne\alpha$ be the colour of $r$. The cycle of colours $\alpha,\beta$ through $r$ continues along $p$ at $t$ and along $q$ at $z$. Suppose instead that $p$ has colour $\alpha$ and $q$ has colour $\beta\ne\alpha$. Then $r$ has the third colour. If $p,q$ lie on a common cycle of colours $\alpha,\beta$, nothing remains to be done. Otherwise the Kempe switch on the cycle through $p$ gives $p$ colour $\beta$ and changes neither $q$ nor $r$, which reduces to the first case.

For the applications, let $n,n'$ be the neighbours of $x$ other than $y$, so that $p$ is the replacement of the path $n-x-n'$. Similarly $q$ replaces $m-y-m'$. If $e$ lies on a triangle $xyz$, then $p$ and $q$ both end at $z$, so they lie in the cut of the three edges at $z$. If $e$ lies on a cycle $x\,y\,m\,n$ of length four, then the edge $r=nm$ misses $x$ and $y$ and survives in $H$, where it joins the end $n$ of $p$ to the end $m$ of $q$. A face of length three or four at $e$ is such a cycle. $\square$

**Digon reductions.** Give the two edges leaving the digon the colour of the replacement edge, and give the two parallel edges the other two colours. This is the two-colour lift of Proposition 9 in which the deleted parallel edge forms $X$. It lifts every Tait colouring of $H$ and changes no other edge.

### Lemma 11 (Double mergers)

Let a safe double merger on $W$ absorb $B$ across $e$ and $C$ across $f$, where $|B|,|C|\ge3$.

1. Suppose $|W|=4$. Write $W=(w_1,w_2,w_3,w_4)$ with $e=w_1w_2$ and $f=w_3w_4$. Then $H$ has a replacement edge $P$ whose path passes through $w_1,w_4$ and a replacement edge $Q$ whose path passes through $w_2,w_3$. Let $P,Q$ have colours $\alpha,\beta$, and choose $\gamma\notin\{\alpha,\beta\}$. Give $e,f$ colour $\gamma$, give $w_1w_4$ the colour different from $\alpha$ and $\gamma$, and give $w_2w_3$ the colour different from $\beta$ and $\gamma$. Every other edge keeps its expanded colour. The result is a Tait colouring of $G$.
2. Suppose that, in one of the two orders of Lemma 4, each single merger satisfies part 2 or part 3 of Lemma 10 when it is performed. Then every Tait colouring of $H$ lifts to $G$ through the intermediate graph. This holds in particular when $|B|,|C|\le4$.

*Proof.* 1. Let $g_i$ be the third edge at $w_i$, and let $s_i$ be its other end. At $w_1$ the faces are $W$, $B$ and the face across $w_4w_1$. The edge $g_1$ separates the last two, so it lies on the boundary of $B$. Likewise $g_2$ lies on $B$, and $g_3,g_4$ lie on $C$. Hence $s_1,s_2$ lie on $B$ and $s_3,s_4$ lie on $C$. Since $B$ and $C$ are vertex-disjoint, $s_1\notin\{w_3,w_4\}$. Moreover $s_1\ne w_2$, since otherwise $g_1$ and $e$ would be parallel and would bound a digon by Lemma 1, whereas the faces at $e$ have lengths at least three. The same holds for the other indices, and $s_1\ne s_4$ because these vertices lie on $B$ and $C$, respectively. After deletion, the marks therefore lie on the two paths $s_1-w_1-w_4-s_4$ and $s_2-w_2-w_3-s_3$, which become $P$ and $Q$. At $w_1$ and $w_4$ the three edges now have the colours $\alpha$, $\gamma$ and the colour different from both. The same holds at $w_2,w_3$ with $\beta$ in place of $\alpha$. All other vertices keep their colours.

2. By Lemma 4 the double merger is the composition $G\to G'\to H$ of two safe single mergers. Lemma 10 lifts a colouring of $H$ to $G'$ and then to $G$. When $|B|,|C|\le4$, absorb $B$ first. The first merger has the face $B$ of length three or four at $e$, and $W$ has length at least four because it has two nonincident edges. The second has the face $C$, untouched by the first merger, at $f$. The other face at $f$ has length $|W|+|B|-4\ge3$. $\square$

Part 1 is the two-colour lift of Proposition 9 in which both exchanges take place on the two surviving edges of $W$.

### Corollary 12 (Unconditional moves)

Call a move **unconditional** if the rules above turn every Tait colouring of the reduced graph into a Tait colouring of the larger graph. Digon reductions, the single mergers of Lemma 10, parts 2 and 3, and the double mergers of Lemma 11 are unconditional. In particular, a single merger is unconditional when one of its two faces has length at most four, and every continuation of a quadrilateral wave is unconditional. A run of Theorem 8 that consists of unconditional moves carries a Tait colouring of $\Theta$ back to the input graph.

*Proof.* A single merger with a digon at the deleted edge is a digon reduction. With a face of length three or four and another face of length at least three, Lemma 10 applies. For a quadrilateral wave, a single continuation has $W$ itself as a face of length four at the deleted edge. A double continuation absorbs two odd faces, to which Lemma 11, part 1, applies. The last statement follows by composing the lifts. $\square$

**Remark (Some inputs require a move outside Corollary 12).** In the dodecahedron every face is a pentagon, and every cycle has length at least five. Its allowed first moves are the initial mergers of two pentagons across an edge $e=xy$. None of them is covered by Corollary 12. Part 3 of Lemma 10 fails, since an edge joining an end of $p$ to an end of $q$ would put $e$ on a cycle of length three or four. Part 2 fails as well. Suppose $p,q$ lie in a cut $\delta(S)$ of $H$ with at most three edges. Adding $x$ and $y$ to $S$ gives a cut of the dodecahedron with the same number of edges, and this cut contains an edge at $x$ and an edge at $y$. The dodecahedron is cyclically $5$-edge-connected, so a cut with at most three edges consists of the three edges at one vertex. That vertex lies outside the enlarged shore, which contains both $x$ and $y$, and it would be a common neighbour of $x$ and $y$. This would create a triangle.

## 5. A safe merger with no two-colour lift

**Proposition 13.** Some digon-free graph in $\mathcal C$ has a safe merger between two faces of length six whose replacement edges lie on no common two-colour cycle in any Tait colouring of the reduced graph. In particular, no Tait colouring of the reduced graph has a two-colour lift, even after Kempe switches.

*Construction.* Use an icosahedral triangulation with poles $N,S$ and two rings $A_0,\ldots,A_4$ and $B_0,\ldots,B_4$, with indices modulo five. Join $N$ to the $A$-ring, $S$ to the $B$-ring, and $A_i$ to $B_i$ and $B_{i-1}$ across the annulus. Delete $NA_0$ to leave a quadrilateral face $N,A_1,A_0,A_4$. This gives the near-triangulation $T'$ of Tilley's Figure 2. Insert the other diagonal $xy$, with $x=A_1$ and $y=A_4$, to obtain a simple plane triangulation $T$. [Tilley, *Kempe-Locking Configurations*, §5](https://www.mdpi.com/2227-7390/6/12/309).

Take $G=T^*$. Each edge of $T$ lies on two distinct triangles, so $G$ is loopless and cubic. Two triangles of $T$ share at most one edge, so $G$ is simple and digon-free. The triangles around a vertex of $T$ form a cycle of $G$, so every edge of $G$ lies on a cycle and $G$ is bridgeless. The vertices $x,y$ have degree six in $T$, and they are joined by one edge. The corresponding hexagons of $G$ therefore share exactly one edge $e$, and the single merger across $e$ is a safe initial merger by Lemma 4.

Let $H$ be the reduced graph, and let $w$ be the dual vertex of its merged face. The endpoints of $e$ are the triangles $xyN$ and $xyA_0$ of $T$. Suppressing them merges the duals of $xN,yN$ into one replacement edge $p$, dual to $wN$, and the duals of $xA_0,yA_0$ into one replacement edge $q$, dual to $wA_0$. Hence $H^*$ arises from $T'$ by identifying $x$ and $y$ to $w$, after which the two pairs of parallel edges from $w$ to $N$ and to $A_0$ are each merged into one edge. A proper four-colouring of $H^*$ therefore gives a proper four-colouring of $T'$ in which $x$ and $y$ both have the colour of $w$.

*A colour constraint in $T'$.* Let a proper four-colouring of $T'$ give $x$ and $y$ colour $0$. Then no path from $N$ to $A_0$ uses only two colours from $\{1,2,3\}$.

Suppose such a path exists. Name its colours $1,2$ so that $N$ has colour $1$, and let $t\in\{1,2\}$ be the colour of $A_0$. The adjacent vertices $A_2,A_3$ are both adjacent to $N$, and each is adjacent to one of $x,y$. They therefore take colours $2$ and $3$. The reflection $A_i\mapsto A_{-i}$, $B_i\mapsto B_{-1-i}$ fixes $N$, $S$ and $A_0$, exchanges $x$ and $y$, and preserves $T'$. We may therefore assume that $A_2$ has colour $2$ and $A_3$ has colour $3$.

Each $B_i$ is adjacent to $A_i$ and $A_{i+1}$. The adjacent vertices $B_4,B_0$ are both adjacent to $A_0$, and each is adjacent to one of $x,y$. They therefore take the two colours other than $0$ and $t$. Their common neighbour $S$ has colour $0$ or $t$. The colours of the $A$-ring restrict $B_1,B_2,B_3$ to $\{1,3\}$, $\{0,1\}$ and $\{1,2\}$, respectively.

- If $S$ has colour $0$, then $B_2$ has colour $1$, so $B_1$ has colour $3$. Then $B_0$ avoids colour $3$, so $B_4$ has colour $3$ and $B_0$ has colour $3-t$. The neighbours of $A_0$ in $T'$ are $x,y,B_0,B_4$, and the neighbours of $B_0$ are $S,B_1,B_4,A_0,x$. Apart from the edge $A_0B_0$, all of them have colour $0$ or $3$. The component of $A_0$ in the subgraph of colours $1,2$ is therefore that single edge, which does not reach $N$.
- If $S$ has colour $t$, then $B_1$ has colour $3$ and $B_2$ has colour $0$. For $t=1$ both facts follow from adjacency to $S$. For $t=2$, adjacency to $S$ gives $B_3$ colour $1$. This forces $B_2$ to have colour $0$ and $B_4$ to have colour $3$, so $B_0$ has colour $1$ and $B_1$ has colour $3$. The neighbours of $N$ in $T'$ are $x,A_2,A_3,y$, and the neighbours of $A_2$ are $N,x,A_3,B_1,B_2$. Apart from the edge $NA_2$, all of them have colour $0$ or $3$. The component of $N$ in the subgraph of colours $1,2$ is therefore that single edge, which does not reach $A_0$.

In both cases the assumed path cannot exist.

*Connection with the lift.* Identify the three edge colours of a Tait colouring of $H$ with the nonzero elements of $\mathbb F_2^2$, and the vertex colours $0,1,2,3$ with all elements of $\mathbb F_2^2$. Colour the faces of $H$ by giving $w$ colour $0$ and adding the colour of each edge crossed by a dual walk. This is well defined. The three colours at a vertex sum to zero, so the colours on every cut sum to zero, and every dual cycle crosses exactly the edges of a cut by the proof of Lemma 2. Moreover, the edges crossed an odd number of times by a closed dual walk form an even subgraph, which is a union of cycles. Neighbouring faces receive colours that differ by a nonzero edge colour, so this is a proper four-colouring of $H^*$ with $w$ coloured $0$.

Suppose $p$ and $q$ lie on one two-colour cycle $Z$ of colours $a,b$. The face $w$ lies on one side of $Z$. The faces $N$ and $A_0$ across $p$ and $q$ from $w$ lie on the other side. Walk along $Z$ from $p$ to $q$ and record the faces on that other side. Consecutive records are equal, or they are separated by the third edge at a vertex of $Z$, whose colour is $a+b$. The first record $N$ has the colour of $p$, which is $a$ or $b$, and adding $a+b$ exchanges $a$ and $b$. Hence every record has colour $a$ or $b$. The records form a walk from $N$ to $A_0$ in $H^*-w=T'-\{x,y\}$, and this walk contains a path that uses two colours from $\{1,2,3\}$. This contradicts the colour constraint. By Lemma 10, no Tait colouring of $H$ has a two-colour lift. $\square$

The following dual colourings give Tait colourings of $H$ and of $G$. For $H$, the first row descends from $T'$ by identifying $x$ and $y$. In each triangle the three vertex colours are distinct, so their differences in $\mathbb F_2^2$ give the three distinct edge colours at the corresponding primal vertex.

| Dual colouring | $N$ | $S$ | $A_0,\ldots,A_4$ | $B_0,\ldots,B_4$ |
|---|---:|---:|---|---|
| $T'$ with $x,y$ both coloured $0$ | 1 | 0 | $(1,0,2,3,0)$ | $(2,3,1,2,3)$ |
| $T$ | 1 | 2 | $(1,0,2,3,2)$ | $(3,1,0,1,0)$ |

**The same obstruction during a wave.** Choose two opposite edges of the hexagon $x^*$ other than $e$. Subdivide them, and join the two new vertices by an edge inside $x^*$. The result is a digon-free member of $\mathcal C$, and the two pentagons into which $x^*$ splits share only the new edge. Their merger is an allowed initial merger that recovers $G$ with $x^*$ active. The obstructed merger with $y^*$ is then an allowed continuation by Theorem 7.

**Avoiding the obstruction.** Proposition 13 obstructs a move, not the procedure. The vertices $N$ and $A_0$ have degree four in $T$, so $N^*$ and $A_0^*$ are quadrilaterals of $G$, and each shares exactly one edge with the hexagon $x^*$. Merging $N^*$ with $x^*$ is an allowed initial merger in $G$. Absorbing $N^*$ is an allowed continuation of the active hexagon in the wave version. Both moves are unconditional by Lemma 10. Whether a selection rule can always avoid obstructed moves is part of the open problem.

## 6. Worked trace with a full colouring lift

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

Construct the input $G_{12}$ by subdividing $14$ at vertex $10$ and $03$ at vertex $11$, and then adding the edge $10\!-\!11$ inside $W$. The two quadrilaterals $(0,1,10,11)$ and $(11,10,4,3)$ share only this edge. The following run of Theorem 8 starts by merging them.

| Move | Vertices | Result |
|---|---|---|
| Single merger across $10\!-\!11$ | $12\to10$ | The active face is $W$, of length four. |
| Double merger across $01,34$ | $10\to6$ | The active face is the digon on $2,5$. |
| Reduction of the active digon | $6\to4$ | The graph is $K_4$ on $\{6,7,8,9\}$, and the wave ends. |
| Single merger across $67$ | $4\to2$ | The graph is $\Theta$. |

Around $W$ the neighbours are $B,U,C,V$, of lengths $3,7,3,7$. No even neighbour exists, and the triangles $B,C$ are vertex-disjoint. The double merger turns the paths $2\!-\!0\!-\!3\!-\!5$ and $2\!-\!1\!-\!4\!-\!5$ into the two parallel edges of the active digon. Reducing that digon replaces the path $6\!-\!2\!-\!5\!-\!7$ by the edge $67$. The two triangles at $67$ give the final merger.

Every move is unconditional by Corollary 12. The colourings below arise in reverse order. A bracket denotes a replacement edge by its path in the next larger graph.

| Graph | Colour 1 | Colour 2 | Colour 3 |
|---|---|---|---|
| $\Theta$ | $89$ | $[8\,6\,9]$ | $[8\,7\,9]$ |
| $K_4$ | $67,\ 89$ | $68,\ 79$ | $69,\ 78$ |
| $G_6$ | $26,\ 57,\ 89$ | $[2\,0\,3\,5],\ 68,\ 79$ | $[2\,1\,4\,5],\ 69,\ 78$ |
| $G_{10}$ | $01,\ 34,\ 26,\ 57,\ 89$ | $02,\ 14,\ 35,\ 68,\ 79$ | $03,\ 12,\ 45,\ 69,\ 78$ |
| $G_{12}$ | $01,\ 34,\ 10\!-\!11,\ 26,\ 57,\ 89$ | $02,\ 45,\ 1\!-\!10,\ 3\!-\!11,\ 68,\ 79$ | $12,\ 35,\ 4\!-\!10,\ 0\!-\!11,\ 69,\ 78$ |

- **$\Theta\to K_4$.** The edge $67$ lies on the triangle $6\,7\,8$, so Lemma 10, part 2, applies. The edges $[8\,6\,9]$ and $[8\,7\,9]$ form a two-colour cycle of colours $2,3$. Exchange these colours on the arc $6\!-\!9\!-\!7$ and give $67$ colour $1$.
- **$K_4\to G_6$.** The digon rule gives $26,57$ the colour $1$ of $67$, and gives the two parallel edges colours $2$ and $3$.
- **$G_6\to G_{10}$.** Apply Lemma 11, part 1, with $(w_1,w_2,w_3,w_4)=(0,1,4,3)$, $P=[2\,0\,3\,5]$ and $Q=[2\,1\,4\,5]$. Then $\alpha=2$, $\beta=3$ and $\gamma=1$, so $01,34$ get colour $1$, $03$ gets colour $3$, and $14$ gets colour $2$.
- **$G_{10}\to G_{12}$.** The edge $10\!-\!11$ lies on a quadrilateral, so Lemma 10, part 3, applies with $p=14$ and $q=03$. They already lie on the cycle $0\!-\!3\!-\!5\!-\!4\!-\!1\!-\!2\!-\!0$ of colours $2,3$, so no Kempe switch is needed. Exchange $2$ and $3$ on the arc $11\!-\!3\!-\!5\!-\!4\!-\!10$ and give $10\!-\!11$ colour $1$.

Each colour class in the last row is a perfect matching of $G_{12}$, so the result is a Tait colouring of the input.
