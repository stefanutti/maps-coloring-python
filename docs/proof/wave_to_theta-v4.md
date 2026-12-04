# Even-face wave reduction of bridgeless plane cubic multigraphs to Theta

*Version 4 · 2 December 2026*

## Open problem

- **Tait-colouring reconstruction.** Find a choice of reduction moves and inverse colouring rules that carry a Tait colouring of $\Theta$ back to every input graph.

## Abstract

Every finite, connected, loopless, bridgeless plane cubic multigraph reduces to the graph $\Theta$ of two vertices joined by three parallel edges. An even face serves as a wave. It absorbs one even neighbour or two odd neighbours until it becomes a digon. Reducing the active digon ends the wave, and a new wave can start if the graph has yet to reach $\Theta$. The local argument uses separation by short cycles in the plane dual.

For the reverse direction, a parity criterion characterises when a given colouring lifts using a single pair of colours. It yields unconditional lifts for several types of moves, including double mergers on quadrilateral waves. A safe merger between two hexagons shows why the general reconstruction requires more. For that merger, every colouring of the reduced graph fails the two-colour criterion.

## 1. Safe mergers

Let $\mathcal C$ be the class of finite, connected, loopless, bridgeless cubic multigraphs embedded in the sphere. Parallel edges are distinct, and degrees count multiplicity. The handshake lemma gives even order. The only member of $\mathcal C$ on two vertices is $\Theta$. The length $|F|$ of a face counts edge occurrences on its boundary. A face of length two is a **digon**.

A **merger** deletes one edge or two edges with disjoint endpoints and suppresses their endpoints. Suppression replaces each path through the resulting degree-two vertices by an edge drawn along the path. A merger is **safe** if it gives another member of $\mathcal C$. A **single merger** joins the faces across the deleted edge. A **double merger** joins a face $W$ with two distinct faces across two of its boundary edges.

### Lemma 1 (Facial cycles and corners)

In $G\in\mathcal C$, each edge has two distinct incident faces, and each facial boundary is a cycle, allowing cycles of length two. At a cubic vertex the three corners belong to distinct faces. Two faces meeting at a vertex share an edge there.

*Proof.* Every edge lies on a cycle. The two sides of the edge belong to different regions of that cycle and hence to different faces. Any two corners at a cubic vertex have a common incident edge, so their faces are distinct and share that edge. In a connected graph on the sphere each face has one boundary walk. A repeated vertex on that walk would use two different corners of the same face. $\square$

In $G\ne\Theta$, two parallel edges always bound a digon. Their endpoints have one further edge each. The two further edges must enter the same side of the parallel pair, since an edge entering a side by itself would be a bridge. The other side is empty by connectivity. In particular, a digon-free member of $\mathcal C$ is simple.

### Lemma 2 (The dual test for deletion)

Let $D=G^*$ be the plane dual, and write $X^*=\{e^*:e\in X\}$ for a set $X$ of primal edges. The graph $G-X$ is connected and bridgeless exactly when each cycle of $D$ contains at least two edges outside $X^*$. This includes dual cycles of length two.

*Proof.* Connectivity and bridgelessness are together equivalent to $|\delta(S)\setminus X|\ge 2$ for every nonempty proper vertex set $S$, where $\delta(S)$ is the cut between $S$ and its complement. Draw each dual edge across its corresponding primal edge. A dual cycle is a Jordan curve and crosses exactly the edges of the cut between its two sides. Conversely, the edges dual to a nonempty primal cut have even degree at every dual vertex. Walking around a primal face crosses from one shore of the cut to the other an even number of times. Thus the dual edges of a cut contain a cycle. If a cut has at most one edge outside $X$, this cycle has at most one edge outside $X^*$. $\square$ [Diestel, *Graph Theory*, §4.6](https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch4.pdf).

### Lemma 3 (Suppression and face lengths)

Let $B_1,\ldots,B_k$ be distinct neighbours of $W$, where $k=1$ or $2$. Each $B_j$ shares just one edge $e_j$ with $W$. If $k=2$, the faces $B_1,B_2$ share no edge. Suppose deleting the $e_j$ leaves a connected bridgeless graph with a degree-three vertex. Suppression then gives a graph in $\mathcal C$ and removes $2k$ vertices. The merged face has length

$$
|W|+\sum_{j=1}^k |B_j|-4k .
$$

Every other face loses one boundary occurrence per suppressed vertex incident with it.

*Proof.* By Lemma 1, $W$ and $B_j$ meet only along $e_j$ and at its endpoints. When $k=2$, the $B_j$ are vertex-disjoint, so the two selected edges are nonincident. Deleting the selected edges creates exactly $2k$ degree-two vertices. In the connected graph after deletion, maximal paths through degree-two vertices end at degree-three vertices. A path returning to the same degree-three vertex would form a cycle attached by that vertex's third edge, making it a bridge. Thus each path has distinct ends. Replacing the paths by edges preserves connectivity and the embedded complement. Every path is on a cycle because any cycle through one of its edges must follow it through each degree-two vertex. The corresponding replacement edge therefore lies on a cycle in the resulting loopless cubic graph.

Deletion joins $W$ to the $B_j$ along the selected edges, removing two boundary occurrences for each edge. At either endpoint of $e_j$, the corners of $W$ and $B_j$ combine into one corner of the merged face. The third corner remains in a face outside the merger because the $B_j$ are vertex-disjoint when there are two of them. Suppressing that endpoint removes one boundary occurrence from each of these two faces. This accounts for a further $2k$ occurrences lost by the merged face, including when a single replacement path contains several suppressed vertices. $\square$

### Lemma 4 (Single and double mergers)

1. Deleting $e$ leaves a connected bridgeless graph exactly when the two incident faces share only $e$. Equivalently, $e$ belongs to no two-edge cut. For $G\ne\Theta$, the resulting single merger is safe.
2. Let $e,f$ lie on $W$ with distinct faces $B,C$ across them. Deletion of both leaves a connected bridgeless graph exactly when each of $B,C$ shares just its selected edge with $W$ and $B,C$ share no edge with one another. Under these conditions, if $G$ has at least six vertices, the double merger is safe. It can also be performed as two safe single mergers in either order.

*Proof.* The dual has no loops by Lemma 1. For a single deletion the only obstruction in Lemma 2 is a dual two-cycle containing $e^*$. It consists of $e^*$ and an edge parallel to it, and its two edges cross a two-edge cut in the primal. Conversely, the dual edges of a two-edge cut must form a two-cycle by the even-degree argument of Lemma 2. At least two degree-three vertices survive the deletion when $G\ne\Theta$, so Lemma 3 applies.

For two deletions, a dual two-cycle containing either selected edge is again an obstruction. Once those two-cycles are excluded, the only possible obstruction is a dual triangle containing both $wB$ and $wC$, where $w$ is the dual vertex of $W$. It exists exactly when $B,C$ are adjacent in the dual. In its absence the two faces are vertex-disjoint in $G$ by Lemma 1, and the selected edges have disjoint endpoints. The order bound ensures that degree-three vertices survive, so Lemma 3 applies. To perform the two mergers in sequence, first join $W$ to $B$ across $e$. The boundary of $C$ is untouched, and $f$ is still its sole edge shared with the enlarged face. The second single merger is therefore safe. The same argument applies in the other order. Both orders remove the same edges and suppress the same paths in the inherited embedding. $\square$

The order bound matters. Join two disjoint digons by a matching from the vertices of one to those of the other. A quadrilateral between them shares one edge with each digon. Deleting these two edges leaves a four-cycle whose vertices all have degree two.

### Digon reduction

A digon in $G\ne\Theta$ has different neighbours across its two edges by Lemma 1. Either edge is therefore eligible for a safe single merger by Lemma 4. After its deletion the surviving digon edge and the two external edges form the path that becomes one replacement edge. The two digon vertices disappear. The two neighbouring faces each shorten by two, by Lemma 3, and every surviving face keeps its parity.

## 2. Starting a wave

**Theorem 5 (Initial merger).** Every digon-free $G\in\mathcal C$ has an edge outside all two-edge cuts whose two incident faces have the same parity. The single merger there creates an even face.

*Proof.* If there is a two-edge cut, choose a smallest shore $S$ among both shores of all such cuts. The degree sum $3|S|=2|E(G[S])|+2$ makes $|S|$ even. A shore on two vertices would contain two parallel edges, so digon-freeness gives $|S|\ge 4$.

Suppose an edge internal to $S$ lies in a two-edge cut $\delta(T)$. Choose the shore $T$ to omit some fixed vertex outside $S$. The internal edge makes $S\cap T$ a nonempty proper subset of $S$, and $S\cup T$ is proper. Cut submodularity gives

$$
|\delta(S\cap T)|+|\delta(S\cup T)|
\le |\delta(S)|+|\delta(T)|=4 .
$$

The difference between the two sides is twice the number of edges between $S\setminus T$ and $T\setminus S$. By bridgelessness both cuts on the left have size at least two, so $S\cap T$ is a smaller shore of a two-edge cut, a contradiction.

Since just two edges leave $S$, some vertex of $S$ has all three incident edges inside $S$. Every edge at that vertex avoids two-edge cuts. If there are no two-edge cuts, any vertex has this property. Among the three faces at the chosen vertex, two have the same parity. The edge between them gives a safe single merger by Lemma 4. Its new length is the sum of their lengths minus four. $\square$

The digon-free hypothesis is needed. Replace each edge $uv$ of a plane $K_4$ by $u-x\rightrightarrows y-v$, with two parallel edges between the new vertices $x,y$. Both attachment edges of each replacement lie on a cycle inherited from $K_4$, and the parallel edges lie on a digon, so the new graph belongs to $\mathcal C$. Each original face now has length nine because its three sides become three-edge paths. The six other faces are digons. Edges between the length-nine faces are the attachment edges of the two-poles and occur in two-edge cuts. Every remaining edge separates faces of opposite parity.

## 3. Continuing a wave and reaching Theta

The **active wave** is a distinguished even face $W$. After a merger on its boundary, the new wave is the face containing the old interior of $W$. Reducing $W$ as a digon ends the wave.

### Lemma 6 (Two nonadjacent neighbours with unique incidences)

Every face $W$ of length at least four has two distinct neighbours that each share exactly one edge with $W$ and share no edge with one another.

*Proof.* In the dual, enumerate the edges out of $w$ in cyclic order as $\varepsilon_1,\ldots,\varepsilon_L$ and write $A_i$ for the other endpoint of $\varepsilon_i$. Consecutive entries are distinct because the two other corners at the corresponding primal vertex belong to different faces. An entry occurs once exactly when its face shares one edge with $W$.

Use the following consequence of Jordan separation. Suppose a dual cycle enters and leaves $w$ along two given incident edges. Any other incident edge whose far endpoint is off the cycle stays in the region into which it leaves $w$. Far endpoints in opposite sectors are therefore distinct and nonadjacent in the entire dual.

If some entry repeats, choose two positions $i,j$ with $A_i=A_j$. The two incident edges form a dual two-cycle. In the closed cyclic interval from $i$ to $j$, choose an equal pair $k,l$ with the fewest positions between them. The open interval between $k,l$ is nonempty because consecutive entries differ. By minimality, its entries are pairwise distinct and differ from $A_k$. Separation along the two-cycle formed by $\varepsilon_k,\varepsilon_l$ forces every occurrence of each of these entries to lie in the open interval. Hence they are unique in the whole rotation. Applying the same argument to the closed interval from $j$ to $i$ gives a unique entry on the other side. Neither unique entry equals $A_i$, so the original two-cycle separates the two chosen neighbours.

If every entry occurs once, take four consecutive positions $1,2,3,4$. If $A_1,A_3$ are nonadjacent, use them. Otherwise an edge $A_1A_3$ forms a dual triangle with $\varepsilon_1,\varepsilon_3$. The edges $\varepsilon_2,\varepsilon_4$ leave $w$ into opposite sectors, and their endpoints are off the triangle. Thus $A_2,A_4$ are nonadjacent. $\square$

**Theorem 7 (Wave continuation).** Let $W$ have even length $L\ge 4$ in $G\in\mathcal C$. There is a safe continuation that absorbs either one even neighbour or two odd neighbours.

*Proof.* An even neighbour $B$ sharing just one edge with $W$ gives a safe single merger, of new length $L+|B|-4$. This is even and is at least two since $L\ge 4$ and $|B|\ge 2$. Otherwise, every neighbour sharing exactly one edge with $W$ is odd. Choose $B,C$ by Lemma 6. Their facial cycles are vertex-disjoint by Lemma 1 and each has length at least three, so the graph has at least six vertices. Lemma 4 gives a safe double merger, of even length $L+|B|+|C|-8\ge 2$. $\square$

In particular, a digon adjacent to $W$ is eligible as an even neighbour. Absorbing it performs a digon reduction and continues the wave at length $L-2$.

**Theorem 8 (Reduction to Theta).** The following procedure reaches $\Theta$ from every $G\in\mathcal C$.

Start with no active face and stop as soon as the graph is $\Theta$.

1. With no active face, reduce any available digon. When the graph is digon-free, use Theorem 5 and make the merged face active.
2. With an active digon, reduce it and clear the active face.
3. With an active face of length at least four, apply Theorem 7 and continue with the merged face.

*Proof.* Every nonterminal state has a move by the digon reduction rule or Theorems 5 and 7. Each move preserves membership in $\mathcal C$, preserves the evenness of any active face, and removes two or four vertices. There are at most $(|V(G)|-2)/2$ moves. Since the procedure can stop only at $\Theta$, it reaches $\Theta$ for every choice allowed by the rules. $\square$

The same descent also permits reductions of nonactive digons during a wave. The active face survives such a reduction and retains its parity.

## 4. When a Tait colouring lifts

A **Tait colouring** assigns one of three colours to each edge, using all three at every vertex. In such a colouring the subgraph on any two colours is a disjoint union of alternating cycles. Exchanging the two colours on one whole cycle is a **Kempe switch** and preserves the Tait colouring. Constructing a Tait colouring for every graph in $\mathcal C$ is the cubic formulation of the Four-Colour Theorem. [Robertson, Sanders, Seymour and Thomas, *The Four Color Theorem*](https://thomas.math.gatech.edu/FC/fourcolor.html).

### Proposition 9 (Parity criterion for a two-colour lift)

Let $X$ be the edges deleted by a safe merger and $H$ its reduced graph. Fix a Tait colouring of $H$ with colours $a,b,c$. Expand the edges of $H$ back into the paths of $G-X$, giving every segment the colour of its replacement edge. Mark the endpoints of $X$ on these paths. A lift using exchanges of $a,b$ in the expanded graph and giving every edge in $X$ colour $c$ exists exactly when both conditions hold.

1. Every path with a mark inherits colour $a$ or $b$.
2. Each expanded cycle of colours $a,b$ contains an even number of marks.

*Proof.* At an old vertex, either both of its edges of colours $a,b$ change or neither does. At a mark, the two incident segments have the same inherited colour. They must have different colours after the exchange, so exactly one of them changes. This requires the first condition, and the number of marks on each expanded cycle must be even because they are the transitions between changed and unchanged segments. Conversely, pair consecutive marks around each expanded cycle, starting at any mark, and exchange $a,b$ along the arcs joining those pairs. This changes exactly one incident segment at each mark and retains proper colouring at the old vertices. Giving the restored edges colour $c$ completes the lift. $\square$

### Consequences for single and double mergers

**Digon.** Give the two external edges the colour of the replacement edge, and give the two parallel edges the other two colours. This lifts every Tait colouring of $H$ while preserving the colours on all edges outside the digon and its attachments.

**Single merger across two faces of length at least three.** The two marked vertices lie on distinct replacement edges $p,q$. Indeed, if they were on the same path, its middle edge would be parallel to the deleted edge, making the merger a digon reduction. By Proposition 9 a two-colour lift is possible from the given colouring exactly when $p,q$ lie on a common two-colour cycle. This yields unconditional lifts in the following cases.

- If either incident face is a triangle, $p,q$ meet at its third vertex and lie on the cycle of their two colours.
- If either incident face is a quadrilateral, its surviving boundary arc gives three consecutive edges $p,r,q$ in $H$. If $p,q$ have the same colour, the pair consisting of that colour and the colour of $r$ gives a common cycle. If $p,q$ have different colours, use their common cycle if it exists. Otherwise apply a Kempe switch in $H$ on the cycle of those colours containing $p$. This brings $p,q$ to the same colour. The edge $r$ has the third colour, so $p,r,q$ now belong to a common cycle of two colours.
- If $p,q$ form a two-edge cut, they have the same colour. Each colour class is a perfect matching, so its number of edges in a cut has the parity of the shore size. In a cut of size two those counts must all be even. A two-colour cycle containing $p$ crosses this cut an even number of times, so it also contains $q$.

**Double merger on a quadrilateral wave.** The selected edges are opposite. The other two edges of the quadrilateral each join two marks, one at an endpoint of each selected edge. Every edge leaving the quadrilateral at a mark belongs to the boundary of the odd face absorbed there. Such an edge cannot reach a mark on the other selected edge because the absorbed faces are vertex-disjoint. An additional edge to the other endpoint of the same selected edge would make a digon, whereas the two incident faces there have lengths at least three. Thus the marks lie on two replacement paths, each with two marks. Choose a pair of colours containing both inherited path colours. Each expanded cycle has an even number of marks, so Proposition 9 lifts every colouring. The exchanges can take place on just the two surviving edges of the quadrilateral.

**Double merger absorbing two triangles.** Factor the double merger using Lemma 4. Each single merger is incident with a triangle at the time it is performed because the two triangles are vertex-disjoint. In reverse, the triangle rule applies twice.

If every move of a trace satisfies one of these unconditional rules, the whole trace lifts from any Tait colouring of $\Theta$. For a general trace the structural rules give face lengths and adjacencies. The parity criterion additionally depends on which two-colour cycles contain the replacement edges.

## 5. A safe initial merger with no two-colour lift

**Proposition 10.** There is a digon-free graph in $\mathcal C$ with a safe merger between two faces of length six whose replacement edges lie on no common two-colour cycle in any Tait colouring of the reduced graph.

*Construction.* Use an icosahedral triangulation with poles $N,S$ and two rings $A_0,\ldots,A_4$ and $B_0,\ldots,B_4$. Indices are modulo five. Join $N$ to the $A$-ring, $S$ to the $B$-ring, and $A_i$ to $B_i$ and $B_{i-1}$ across the annulus. Delete $NA_0$ to leave a quadrilateral $N,A_1,A_0,A_4$, giving the near-triangulation $T'$ in Tilley's Figure 2. Insert the other diagonal $xy$ with $x=A_1$ and $y=A_4$ to obtain a simple plane triangulation $T$. [Tilley, *Kempe-Locking Configurations*, §5](https://www.mdpi.com/2227-7390/6/12/309).

Take $G=T^*$. Each edge of $T$ has two distinct incident triangles, so $G$ is loopless and cubic. Any two triangles of $T$ share at most one edge, and the triangles around a vertex of $T$ give a cycle in $G$. Thus the connected dual is digon-free and bridgeless. The vertices $x,y$ of $T$ both have degree six, and the corresponding faces of $G$ share exactly one edge $e$. This is a safe initial merger by Lemma 4.

In the reduced graph $H$, let $w$ be the dual vertex of the merged face. To obtain $H^*$ from $T'$, identify $x,y$ to $w$ and merge each pair of parallel edges from $w$ to their common neighbours $N,A_0$. Indeed, the triangles $xyN$ and $xyA_0$ correspond to the two endpoints of $e$, and suppressing those endpoints gives the replacement edges dual to $wN$ and $wA_0$. A proper four-colouring of $H^*$ thus gives a proper four-colouring of $T'$ with $x,y$ both coloured like $w$.

*A colour constraint in $T'$.* In any proper four-colouring of $T'$ with $x,y$ both coloured $0$, there is no path from $N$ to $A_0$ using a pair of colours from $\{1,2,3\}$. To see this, suppose such a path exists. Relabel its colours as $1,2$ with $N$ coloured $1$, and write $t\in\{1,2\}$ for the colour of $A_0$. The vertices $A_2,A_3$ are adjacent to one another and each sees colours $0,1$. They take colours $2,3$. By reflecting the rings, assume $A_2$ has colour $2$ and $A_3$ has colour $3$.

The adjacent vertices $B_0,B_4$ each see $0$ and $t$, so together they use the two other colours. Since $S$ sees both, its colour is $0$ or $t$. The neighbours on the $A$-ring give $B_1,B_2,B_3$ colours in $\{1,3\},\{0,1\},\{1,2\}$, respectively.

- If $S$ has colour $0$, then $B_2$ has colour $1$ and $B_1$ has colour $3$. Thus $B_0$ takes the colour of its pair other than $3$, and $B_4$ has colour $3$. In the subgraph on colours $1,2$ the component of $A_0$ consists of just the edge $A_0B_0$. All their other neighbours have colours $0$ or $3$.
- If $S$ has colour $t$, then $B_1$ has colour $3$ and $B_2$ has colour $0$. For $t=1$ this follows from adjacency to $S$. For $t=2$, adjacency to $S$ gives $B_3$ colour $1$, which forces $B_2$ to have colour $0$ and $B_4$ colour $3$. Hence $B_0$ has colour $1$ and $B_1$ colour $3$. In the subgraph on colours $1,2$ the component of $N$ now consists of just the edge $NA_2$.

Either component excludes the proposed path.

*Connection with the lift.* Identify the three edge colours of a Tait colouring of $H$ with the nonzero elements of $\mathbb F_2^2$. Colour its faces by starting with $0$ at $w$ and adding the edge colour at each crossing of a dual walk. This is consistent because at each primal vertex the three edge colours sum to zero. Summing over the vertices of a cut shore gives zero on the cut. In particular every dual cycle has sum zero by Lemma 2's cut argument, and every closed dual walk decomposes into cycles and backtracks. The resulting vertex colouring of $H^*$ is proper.

Suppose the two replacement edges lie on one cycle of colours $a,b$. The merged face lies on the same side of this Jordan curve at both edges. Follow the other side of the curve in order. At consecutive edges the faces on that side are equal or separated by the third edge at their common vertex. That third edge has colour $a+b$. Starting from the face across a replacement edge from $w$, every face encountered on this side of the curve therefore has colour $a$ or $b$. This walk of faces connects $N$ to $A_0$ in $H^*$. It avoids $w$ and therefore gives the same walk, and hence a path, in $T'$. This contradicts the colour constraint. Proposition 9 rules out a two-colour lift from any colouring of $H$. $\square$

The following dual colourings give Tait colourings of both graphs. For $H$ the listed colouring descends from $T'$ by identifying $x,y$. Each dual triangle has three distinct vertex colours, so their differences in $\mathbb F_2^2$ give the three distinct edge colours at the corresponding primal vertex.

| Dual colouring | $N$ | $S$ | $A_0,\ldots,A_4$ | $B_0,\ldots,B_4$ |
|---|---:|---:|---|---|
| $T'$ with $x,y$ both coloured $0$ | 1 | 0 | $(1,0,2,3,0)$ | $(2,3,1,2,3)$ |
| $T$ | 1 | 2 | $(1,0,2,3,2)$ | $(3,1,0,1,0)$ |

The same obstruction can arise during an active wave. Subdivide two opposite boundary edges of one of the hexagons in $G$ and join the new vertices inside it. The two pentagons share just the inserted edge. Their initial merger recovers $G$ with the hexagon active, and the obstructed merger is now an allowed continuation.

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

Construct the input $G_{12}$ by subdividing $14$ at vertex $10$ and $03$ at vertex $11$, then adding the edge $10\!-\!11$ inside $W$. The two quadrilaterals it separates share just this edge. The following trace starts by merging them.

| Move | Vertices | Result |
|---|---|---|
| Single merger across $10\!-\!11$ | $12\to10$ | The active face is $W$, of length four. |
| Double merger across $01,34$ | $10\to6$ | The active face is the digon on $2,5$. |
| Reduce the active digon | $6\to4$ | The graph is $K_4$ on $\{6,7,8,9\}$ and the wave ends. |
| Single merger across $67$ | $4\to2$ | The graph is $\Theta$. |

Around $W$ the neighbouring faces are $B,U,C,V$ of lengths $3,7,3,7$. The triangles $B,C$ are disjoint, and the double merger turns the paths $2\!-\!0\!-\!3\!-\!5$ and $2\!-\!1\!-\!4\!-\!5$ into the two parallel edges of the active digon. Reducing that digon replaces its attachment path by $67$. The two triangles incident with $67$ then give the final merger.

In reverse, the triangle rule lifts the final merger to $K_4$, the digon rule restores the two parallel edges, and the quadrilateral double-merger rule restores $G_{10}$. The first merger had two quadrilaterals, so the single-merger rule completes a Tait colouring of $G_{12}$ from any colouring of $\Theta$.
