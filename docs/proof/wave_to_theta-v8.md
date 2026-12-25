# Even-face wave reduction of bridgeless plane cubic multigraphs to Theta

*Version 8 · 2 December 2026*

## Abstract

Every finite, connected, loopless, bridgeless planar cubic multigraph reduces to the graph $\Theta$ of two vertices joined by three parallel edges. The reduction proceeds in waves. A wave starts with the merge of two faces into an even face that then absorbs one even neighbour or two odd neighbours at a time, so that its length stays even, until it becomes a digon. Reducing that digon ends the wave, and a new wave starts unless the graph is already $\Theta$. The local step rests on separation by short cycles in the plane dual. The challenge is to choose edges whose removal keeps the graph connected and free of bridges. All steps of this algorithm have been proved. This reduction algorithm is part of my work towards a pencil-and-paper proof of the [Four Color Theorem](https://four-color-theorem.com/). It does not prove the theorem by itself: recovering a colouring on the way back from $\Theta$ is a separate problem, not treated here.

## 1. Main theorem and reduction rules

The input belongs to a class we denote by $\mathcal C$. A graph in $\mathcal C$ has at least one vertex and finitely many vertices and edges. Its drawing on the sphere is part of the input. Edges in this drawing meet only at shared endpoints.

- Connected means that you can get from any vertex to any other by following edges.
- A multigraph can have several distinct edges joining the same pair of vertices. These are parallel edges.
- A loop has the same vertex at both ends. The graphs here are loopless, so they have no loops.
- A bridge is an edge whose removal disconnects the graph. The graphs here are bridgeless, so deleting any one edge leaves the graph connected.
- Cubic means that exactly three edges meet at every vertex. Parallel edges count separately. The number of edges at a vertex is its degree.
- Planar means that the graph can be drawn on the sphere so that edges meet only at shared endpoints.

The drawing divides the sphere into regions called faces. We write $|F|$ for the length of face $F$, the number of edge occurrences encountered when going around its boundary. Two faces are neighbours if they share an edge. A face of length two is a digon. A graph is digon-free when it has no digons.

The order of a graph is its number of vertices. If a cubic graph has $n$ vertices and $m$ edges, counting the ends of its edges gives $3n=2m$. Thus $n$ is even. A loopless cubic graph on just two vertices must have three edges between them, so it is $\Theta$.

A cut consists of the edges crossing between two nonempty groups of vertices. For a set $S$ of vertices that is neither empty nor the whole vertex set, write $\delta(S)$ for the edges with one end in $S$ and the other outside it. A two-edge cut is a cut with exactly two edges. When the bars surround a set, as in $|\delta(S)|$, they count its elements.

A merger deletes one edge, or two edges with disjoint endpoints, and then suppresses the vertices at their ends. Each of these vertices loses one of its three incident edges and has degree two after deletion. Where several degree-two vertices form a chain, we replace the chain by a single edge drawn along the same route. The notation $i-j$ denotes the edge joining $i$ and $j$. For example, the path $a-u-v-b$ becomes the edge $a-b$ when $u$ and $v$ are suppressed. A merger is safe when the resulting graph still belongs to $\mathcal C$.

A single merger joins the two faces on either side of the deleted edge. A double merger joins a face $W$ with two distinct neighbours, one across each deleted edge. The parity of a face tells us whether its boundary length is even or odd. After a merger on an active wave, the face containing its old interior becomes the new active wave. A digon reduction is a single merger across one of the two edges of a digon. Reducing the active digon ends that wave.

**Main theorem (Reduction to Theta).** Every graph in $\mathcal C$ reaches $\Theta$ by the procedure below, for every sequence of choices it allows. A graph with $n$ vertices takes at most $(n-2)/2$ moves.

Start with no active face. Before taking a move, check whether the graph is already $\Theta$. If it is, stop.

1. No active face. If the graph has a digon, reduce any one of its digons. If it has no digons, choose an edge outside all two-edge cuts with two even faces or two odd faces on its sides. Merge the two faces across that edge and make the result active. Theorem 5 proves that such an edge exists.
2. The active face is a digon. Reduce it and clear the active face.
3. The active face $W$ has at least four sides. Choose either merger below and make the resulting face active. Theorem 7 proves that at least one choice is available.

   - Merge $W$ with an even neighbour that shares exactly one edge with it.
   - Merge $W$ with two distinct odd neighbours. Each must share exactly one edge with $W$, and the two must share no edge with one another.

## 2. Faces and safe mergers

### Lemma 1 (Faces, corners and parallel edges)

1. Every edge of a graph in $\mathcal C$ has a different face on each side. The boundary of every face is a cycle, possibly a cycle of length two.
2. The three corners at a vertex, the regions between consecutive edges there, belong to three distinct faces. Two faces meeting at a vertex share an edge at that vertex.
3. In a graph of $\mathcal C$ other than $\Theta$, any pair of parallel edges encloses a digon. In particular, if a graph in $\mathcal C$ has no digons, it has no parallel edges. It also has no loops by the definition of $\mathcal C$. A graph with neither loops nor parallel edges is called simple.

*Proof.* A cycle follows distinct edges and returns to its starting vertex, visiting each of its other vertices only once. In a multigraph, two parallel edges can form a cycle of length two. To find a cycle through an edge $e$, remove $e$ and take a shortest path between its endpoints. Such a path exists because removing $e$ leaves the graph connected. The path together with $e$ forms a cycle.

In the drawing, the cycle is a simple closed curve. The Jordan curve theorem says that such a curve divides the sphere into two regions. The two sides of $e$ lie in different regions, so they belong to different faces.

Call the three edges at a cubic vertex $e_1,e_2,e_3$ in circular order. The corners lie between $e_1$ and $e_2$, between $e_2$ and $e_3$, and between $e_3$ and $e_1$. Any two corners thus lie on opposite sides of one of these edges. Since that edge has different faces on its two sides, the corners belong to different faces, which share the edge.

When we trace a face boundary, we walk along its edges and turn through its corners. For a connected graph drawn on the sphere, each face has a single closed boundary walk that goes through each of its corners once. A repeated vertex on that walk would mean that two of its corners belong to the same face. Therefore the boundary is a cycle.

Now consider two parallel edges between $x$ and $y$. If there is a third parallel edge, all three edges at each endpoint join $x$ to $y$. Because the graph is connected, it is then $\Theta$, and its faces all have length two. Otherwise each endpoint has one further edge. The two parallel edges form a closed curve. If the two further edges entered different sides of it, each would be the sole connection from its side to the rest of the graph and would be a bridge. Both edges must therefore enter the same side. The other side contains no part of the graph, since the graph is connected. It is a face bounded by just the two parallel edges, hence a digon. $\square$

### Lemma 2 (Suppression and face lengths)

Let $W$ be a face of a graph in $\mathcal C$ and let $k$ be either one or two. Choose $k$ distinct neighbours $B_1,\ldots,B_k$ of $W$. Each $B_j$ shares just one edge $e_j$ with $W$. When there are two neighbours, require also that they share no edge with each other.

Suppose deleting the selected edges leaves a connected, bridgeless graph with at least one vertex of degree three. Then the merger is safe and removes $2k$ vertices. The merged face has length

$$
|W|+\sum_{j=1}^k |B_j|-4k .
$$

Every other face loses one edge occurrence from its boundary for each suppressed vertex on it.

*Proof.* By Lemma 1, two faces that meet at a vertex share an edge there. Since $W$ and $B_j$ share only $e_j$, they meet only along that edge and at its endpoints. In the case $k=2$, the two neighbours have no vertices in common, so the two selected edges have disjoint endpoints. Deleting the selected edges makes exactly $2k$ vertices have degree two.

After deletion, follow a chain through degree-two vertices. It cannot form a separate component consisting entirely of degree-two vertices, since the graph is connected and some vertex has degree three. The chain therefore has degree-three vertices at its ends. If both ends were the same vertex, the chain would form a cycle attached at that vertex. Its third edge would be the only edge linking the cycle to the rest of the graph, making it a bridge. Thus the endpoints are distinct.

Replacing each chain by an edge preserves connectedness, and each remaining vertex still has degree three. Since the replacement follows the same route, it introduces no crossing and leaves the regions of the drawing in place. Its distinct endpoints ensure that it is no loop. Every edge of the graph after deletion lies on a cycle. Whenever such a cycle reaches a degree-two vertex, it must follow the other edge of the chain. Suppression therefore shortens these cycles. Each edge of the new graph still lies on a cycle, so the result is bridgeless.

To count the sides of the merged face, first add the lengths of $W$ and all the $B_j$. Each deleted edge occurred twice in that sum, once on each of its two faces. Removing the $k$ edges therefore removes $2k$ occurrences.

At either endpoint of $e_j$, the corners of $W$ and $B_j$ join when we delete the edge. The third face at that endpoint stays outside the merger. It differs from $W$ and $B_j$ by Lemma 1, and it cannot be the other absorbed neighbour because the two neighbours have no common vertex. At the resulting degree-two vertex, one corner is therefore on the merged face and one is on a surviving face. Suppressing the vertex replaces two successive edges with one on each of these boundaries. The merged face loses one further occurrence at each of the $2k$ endpoints, for a total loss of $4k$. Each surviving face loses one occurrence per suppressed vertex on its boundary. $\square$

### Lemma 3 (The dual test for deletion)

The plane dual $D=G^*$ is a graph drawn on the same sphere. Place a dual vertex inside each face of $G$. Within a face, draw arcs from that point to the edges on its boundary, meeting one another only at the dual vertex. For each original edge $e$, join the two arcs from its incident faces across $e$. This gives a dual edge $e^*$ that crosses $e$ once and crosses no other original edge. If two faces share several original edges, the corresponding dual edges are parallel. Lemma 1 ensures that the dual has no loops.

Let $X$ be the set of original edges we want to delete and $X^*$ the corresponding set of dual edges. The graph $G-X$, which keeps the vertices and deletes the edges of $X$, is connected and bridgeless exactly when every cycle of $D$ contains at least two edges outside $X^*$. This includes dual cycles formed by two parallel edges.

*Proof.* First look at a cut in the original graph. If all its edges are deleted, the two groups of vertices become disconnected. If just one edge survives, it is a bridge. Conversely, a disconnected graph has a cut with no surviving edges, and a bridge gives a cut with just that bridge surviving. The deletion is therefore safe for connectivity and bridgelessness exactly when at least two edges survive across every cut.

A cycle of $D$ is a simple closed curve on the sphere. Its dual edges cross exactly the original edges that have endpoints on opposite sides of the curve. Those original edges make up a cut. Thus a dual cycle with at most one edge outside $X^*$ gives a cut with at most one surviving edge.

For the other direction, take a cut $\delta(S)$ with at most one surviving edge. Go around any face of $G$ and mark where its boundary crosses between vertices in $S$ and vertices outside $S$. The boundary returns to its starting point, so it changes sides an even number of times. In the dual, this means that the edges corresponding to the cut give every dual vertex even degree.

The cut is nonempty because $G$ is connected. Follow its corresponding dual edges. On reaching a vertex for the first time, the arrival uses one of a positive even number of edges, so there is another edge to follow. Since the graph is finite, eventually we visit a vertex twice. The part between those two visits is a cycle. It uses only edges of the cut, so at most one of its edges lies outside $X^*$. $\square$ [Diestel, *Graph Theory*, §4.6](https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch4.pdf).

### Lemma 4 (Single and double mergers)

1. One deleted edge. Deleting $e$ leaves a connected, bridgeless graph exactly when its two incident faces share just $e$. Equivalently, $e$ lies in no two-edge cut. If $G$ is different from $\Theta$, the single merger is then safe.
2. Two deleted edges. Let $e$ and $f$ be edges of $W$, with distinct faces $B$ and $C$ across them. Deleting both leaves a connected, bridgeless graph exactly when $W$ shares just $e$ with $B$, $W$ shares just $f$ with $C$, and $B$ and $C$ share no edge. If $G$ has at least six vertices, these conditions give a safe double merger. It can also be performed as two safe single mergers, in either order.

*Proof.* By Lemma 3, a deletion causes a problem if a dual cycle has at most one edge outside the deleted set of dual edges.

For one deletion, the only such cycle has length two. It must use $e^*$ and a parallel dual edge. A second dual edge parallel to $e^*$ means that the two faces at $e$ also share a second original edge. By the cut argument in Lemma 3, such a pair in the dual corresponds to a two-edge cut in the original graph. Conversely, the two dual edges of a two-edge cut have even degrees at their endpoints. With no dual loops, this means they are parallel. If $G$ is different from $\Theta$, it has at least four vertices, so after deleting $e$ at least two vertices still have degree three. Lemma 2 now gives a safe merger.

For two deletions, a dual cycle with at most one surviving edge can have at most three edges in all. Hence only cycles of length two and three can cause trouble. In the dual, $e^*$ and $f^*$ go from the vertex of $W$ to two different vertices, those of $B$ and $C$. A two-edge cycle that causes a problem pairs one of the selected dual edges with another edge to the same face. This is ruled out when each neighbour shares just its selected edge with $W$.

A cycle of length three with at most one surviving edge must use both $e^*$ and $f^*$. It closes exactly when the vertices of $B$ and $C$ are joined by a dual edge, which means those faces share an original edge. So the three conditions rule out every obstruction, and each is necessary. Since $B$ and $C$ have no shared edge, Lemma 1 gives that they also have no shared vertex. In particular the four endpoints of $e$ and $f$ are distinct. With at least six vertices, at least two keep degree three, so Lemma 2 applies.

To perform this double merger in two steps, first merge $W$ with $B$ across $e$. This changes no edge of the boundary of $C$, since $B$ and $C$ have no vertex in common. The enlarged face still shares only $f$ with $C$, and the graph still has at least four vertices. So the second merger is safe by the single-edge rule. Starting with $C$ works for the same reason. Both orders delete the same two edges and shorten the same paths in the drawing. $\square$

## 3. Existence of the prescribed moves

### Digon reduction

Let $D$ be a digon in a graph different from $\Theta$. Its parallel edges join the same two vertices, $u$ and $v$. Each of its two edges has another face across it. Call these $P$ and $Q$. At $u$ these are two different corners, so Lemma 1 ensures that $P$ and $Q$ are distinct. Each shares just one edge with $D$, so Lemma 4 allows either edge to be deleted.

After the deletion, the surviving edge of the digon connects the two degree-two vertices $u,v$. It and the two edges leaving the digon now form a path. Suppress $u,v$ to replace that path by one edge.

![A digon reduced to a single edge between a and b after deleting one parallel edge and suppressing u and v.](figures/digon-reduction.svg)

Deleting the dashed edge leaves the path a–u–v–b. Suppressing u and v replaces that path with one edge.

Suppose $D$ merges with $P$. The merged face has length $2+|P|-4=|P|-2$ by Lemma 2. The face $Q$ loses one side at each suppressed vertex, so it also becomes two sides shorter. The same count holds with the names interchanged if $D$ merges with $Q$. Every other face keeps its length. Thus the parity of each surviving face is preserved.

Two digons can share an edge only in $\Theta$. At a vertex of the shared edge, the digons occupy the two corners on either side of it. Their other edges are therefore distinct, and both join the same endpoints. These three edges use up the degree of both vertices, so connectedness gives $\Theta$.

### Theorem 5 (Initial merger)

If a graph in $\mathcal C$ has no digons, it has an edge outside all two-edge cuts whose two incident faces are both even or both odd. Merging across that edge is safe and creates an even face.

*Proof.* First we look for a vertex whose three edges all avoid two-edge cuts. If the graph has no two-edge cuts, every vertex works.

Otherwise, among the two sides of all two-edge cuts, choose a side $S$ with the fewest vertices. If $m$ is the number of edges having both ends inside $S$, the degree count gives $3|S|=2m+2$. Each internal edge contributes twice, and the two edges crossing the cut contribute once each. Thus $|S|$ is even. If $S$ had just two vertices, the equation would require two edges between them. The graph has no digons and hence no parallel edges by Lemma 1. Therefore $S$ has at least four vertices.

Now suppose an edge lying entirely inside $S$ belongs to some two-edge cut $\delta(T)$. Choose the side called $T$ so that it leaves out a fixed vertex from outside $S$. Then $S\cap T$, the vertices in both sets, is a nonempty proper subset of $S$. It contains exactly one end of the edge in question. Also $S\cup T$, the vertices in at least one set, leaves out the fixed vertex. Both sets therefore define cuts.

Write $e(A,B)$ for the number of edges between two disjoint sets $A$ and $B$. Here $S\setminus T$ is the part of $S$ outside $T$, and $T\setminus S$ is the part of $T$ outside $S$. The cut counts satisfy

$$
|\delta(S\cap T)| + |\delta(S\cup T)| + 2\,e(S\setminus T,\,T\setminus S) = |\delta(S)| + |\delta(T)| = 4 .
$$

To see the equality, count one edge at a time. An edge from $S\setminus T$ to $T\setminus S$ is counted twice on the right and in neither of the first two cuts on the left. The extra term on the left accounts for those edges. Each other edge contributes equally to the two sides.

![An edge joins one vertex only in S to another only in T, crossing the boundary of each set.](figures/overlapping-cuts.svg)

The marked edge crosses both cuts, so it contributes once to each cut count.

Every cut has at least two edges. A cut with none would disconnect the graph, and a cut with one would make that edge a bridge. So the two cuts on the left must each have size two. In particular $S\cap T$ is a smaller side of a two-edge cut, contrary to our choice of $S$. This proves that every edge with both ends in $S$ avoids all two-edge cuts.

Only two edges leave $S$, and they can touch at most two vertices inside $S$. Since $S$ has at least four vertices, choose a vertex touched by neither. All three of its edges lie inside $S$ and have the desired property.

At that vertex, there are three distinct faces by Lemma 1. Since there are only two possible parities, at least two faces have the same parity. Their shared edge at the vertex avoids all two-edge cuts, so the merger is safe by Lemma 4. If their lengths are $p$ and $q$, the new length is $p+q-4$ by Lemma 2, and it is even. $\square$

### Lemma 6 (Finding two neighbours that share no edge)

Every face $W$ of length at least four has two distinct neighbours with the following properties. Each shares exactly one edge with $W$, and they share no edge with each other.

*Proof.* In the dual, let $w$ be the vertex for $W$. Read the edges at $w$ in circular order as $\varepsilon_1,\ldots,\varepsilon_L$. Let $A_i$ be the original face represented by the far endpoint of $\varepsilon_i$. The list $A_1,\ldots,A_L$ therefore records the neighbours we see as we go around $W$. A name can occur several times if its face shares several edges with $W$.

Two consecutive names differ, including the last and the first. The corresponding two sides of $W$ meet at a vertex. There the two faces across those sides occupy different corners by Lemma 1. A name occurs exactly once in the entire circular list precisely when its face shares just one edge with $W$.

**Separation in the circular list.** Imagine a dual cycle passing through $w$ along two edges. These two edges divide the other edges at $w$ into two groups, one between them in each direction around the circle. An edge in one group, whose far endpoint is off the cycle, stays on that side of the cycle after leaving $w$. Thus two such edges in opposite groups end at different vertices. An edge joining their far endpoints would have to cross the cycle, which the plane drawing forbids.

**When a name repeats.** Choose two occurrences $A_i=A_j$. The edges $\varepsilon_i$ and $\varepsilon_j$ are parallel in the dual and form a cycle of length two. The two occurrences split the circular list into two intervals, one on each side of that cycle.

In the first interval, including its endpoints, find the closest pair of equal names. There is such a pair because the endpoints are equal. Between the closest pair there is at least one entry, since consecutive entries differ. All the entries between them are different from one another and from the endpoints. Otherwise, there would be a closer pair of equal names.

Pick one entry between that pair. The two occurrences at the ends of the shorter interval form a dual cycle of length two. If the chosen name occurred outside the interval, the corresponding edge at $w$ would leave on the opposite side of the cycle and reach the same far endpoint. Separation forbids this. The chosen name occurs only once in the whole list. For example, if the shortest repeat is the segment $B,C,B$, the $C$ between the two occurrences of $B$ cannot occur on their other side.

Apply the same argument to the second of the original intervals. We now have a name occurring once on each side of the cycle formed by $\varepsilon_i,\varepsilon_j$. Both names differ from the repeated name $A_i=A_j$. By separation, their dual vertices are distinct and have no edge between them. The corresponding faces therefore share no edge.

**When every name occurs once.** Take four consecutive entries, labelled $A_1,A_2,A_3,A_4$. If $A_1$ and $A_3$ share no edge, use them. If they share an edge, its dual edge, together with $\varepsilon_1$ and $\varepsilon_3$, forms a triangle in the dual. At $w$, the edges $\varepsilon_2$ and $\varepsilon_4$ leave into opposite sides of that triangle. Their far endpoints are off the triangle because the four names are distinct. By separation, $A_2$ and $A_4$ share no edge. In either case the two chosen names occur once. $\square$

![In the dual, A₂ is inside the triangle through w, A₁ and A₃, and A₄ is outside it. Joining A₂ to A₄ would cross the triangle.](figures/dual-cycle-separation.svg)

The dual triangle separates A₂ and A₄. The dashed segment marks the crossing that an edge between them would require.

### Theorem 7 (Wave continuation)

Let the active face $W$ have even length $L\ge4$. There is a safe single merger with an even neighbour or a safe double merger with two odd neighbours. The merged face has even length at least two.

*Proof.* The graph differs from $\Theta$ because $W$ has at least four sides and all faces of $\Theta$ are digons. Suppose first that an even neighbour $B$ shares just one edge with $W$. The single merger is safe by Lemma 4. The new length is $L+|B|-4$. It is even because $L$ and $|B|$ are even. It is at least two because $L\ge4$ and $|B|\ge2$.

Now suppose that no even neighbour shares just one edge with $W$. Lemma 6 gives two neighbours $B,C$ that each share exactly one edge with $W$ and share no edge with one another. Both must be odd. Each has at least three boundary vertices, since its boundary is a cycle of odd length. These two sets of vertices are disjoint by Lemma 1, so the graph has at least six vertices. Thus the double merger is safe by Lemma 4. The new length is $L+|B|+|C|-8$. The two odd lengths add to an even number, so the result is even. The lower bound is $4+3+3-8=2$. $\square$

A digon next to $W$ counts as an even neighbour. It shares just one edge with $W$ because its two neighbours are distinct. Absorbing it performs a digon reduction and shortens the active boundary by two.

## 4. Proof of the main theorem

*Proof.* Suppose the current graph differs from $\Theta$. With no active face, either there is a digon to reduce or Theorem 5 supplies an initial merger. With an active digon, the digon reduction is safe. Any other active face has even length at least four, so Theorem 7 supplies a safe continuation. These cases cover every nonterminal state. The rules preserve membership in $\mathcal C$. If a move leaves an active face, its length is even.

The active face can grow during a move. For instance, merging two six-sided faces gives length $6+6-4=8$. It is the number of vertices that decreases every time, by two for a single merger and by four for a double merger. Starting with $n$ vertices, after $m$ moves at most $n-2m$ vertices remain. Since a graph in $\mathcal C$ always has at least two vertices, $m\le(n-2)/2$. The procedure therefore ends, and $\Theta$ is the only state in which the rules tell it to stop. $\square$

It is also possible to reduce a digon during a wave when that digon is different from the active face. Only the two neighbouring faces get shorter. If the active face is one of them, its length drops by two and stays even. If it is elsewhere, its length stays the same. An active digon cannot be a neighbour of the digon being reduced, since two digons can be neighbours only in $\Theta$.

## 5. Worked reduction to Theta

The drawing below shows the starting graph $G_{12}$. Each face label gives its length in parentheses.

![Plane drawing of G12 with numbered vertices and all eight faces labelled with their lengths. Edge 10–11 is highlighted.](figures/worked-example-g12.svg)

The graph is connected, every vertex has degree three, and every edge lies on a cycle. Its eight faces have lengths $3,3,3,3,4,4,8,8$, so there are no digons.

| Move                                      | Vertices before and after | Result                                                 |
| ----------------------------------------- | ------------------------- | ------------------------------------------------------ |
| Merge across $10-11$                    | $12\to10$               | The active face is the quadrilateral $W$.            |
| Merge across $0-1$ and $3-4$ together | $10\to6$                | The active face is the digon on $2,5$.               |
| Reduce the active digon                   | $6\to4$                 | The remaining vertices form $K_4$ and the wave ends. |
| Merge across $6-7$                      | $4\to2$                 | The graph is $\Theta$ on vertices $8,9$.           |

To start the wave, delete $10-11$ and suppress vertices $10$ and $11$. The path $0-11-3$ on the left becomes edge $0-3$, and $1-10-4$ on the right becomes edge $1-4$. The shaded faces $W_1$ and $W_2$ merge into the active quadrilateral $W$ with boundary $(0,1,4,3)$ in $G_{10}$. Each of $U$ and $V$ loses one side in this move.

| Face    | Boundary            |
| ------- | ------------------- |
| $W$   | $(0,1,4,3)$       |
| $B$   | $(0,2,1)$         |
| $C$   | $(3,4,5)$         |
| $U$   | $(1,2,6,8,7,5,4)$ |
| $V$   | $(0,3,5,7,9,6,2)$ |
| $D$   | $(6,9,8)$         |
| $E$   | $(7,8,9)$         |

The faces around $W$ are $B,U,C,V$, with odd lengths $3,7,3,7$. The triangles $B$ and $C$ are disjoint and share just $0-1$ and $3-4$, respectively, with $W$. Delete those two edges to absorb both triangles. Suppressing $0,1,3,4$ turns the paths $2-0-3-5$ and $2-1-4-5$ into parallel edges. They bound the new active digon, whose length is $4+3+3-8=2$.

![Deleting edges 0–1 and 3–4 lets the paths 2–0–3–5 and 2–1–4–5 become the two parallel edges between vertices 2 and 5.](figures/double-merger-to-digon.svg)

This drawing shows the part of $G_{10}$ around $W$ and the resulting digon. The short segments at $2$ and $5$ lead to $6$ and $7$, respectively.

Delete either edge of the active digon and suppress vertices $2$ and $5$. The surviving path $6-2-5-7$ becomes edge $6-7$, completing $K_4$, the graph with every pair of its four vertices joined by an edge. The wave ends with this digon reduction.

In $K_4$, we have four triangles $(6,9,8)$, $(8,9,7)$, $(6,8,7)$ and the surrounding area $(6,7,9)$. All are odd with lenght equal to 3. Merging any edge between two triangles starts a new wave that takes directly to $\Theta$.

## 6. Why the hypotheses are needed

### The order bound for double mergers

Take two digons, one on $a,b$ and one on $c,d$, and join them by $a-c$ and $b-d$. The four-sided face between the digons shares one edge with each. Delete the two shared edges. A cycle $a-b-d-c-a$ remains, with degree two at every vertex. There is no degree-three vertex to serve as an endpoint for a replacement path. This is why the double-merger lemma requires at least six vertices.

### The digon-free hypothesis for starting a wave

Take a drawing of $K_4$. Replace each edge $u-v$ by a connection from $u$ to a new vertex $x$, two parallel edges between $x$ and a new vertex $y$, and an edge from $y$ to $v$. For each replacement, the parallel edges enclose a digon, and the two attachment edges $u-x$ and $y-v$ still lie on a cycle inherited from $K_4$. The resulting graph belongs to $\mathcal C$.

Each original triangular face now has nine sides, since each of its three original sides is replaced by a route of three edges. There are also six digons, one for each replaced edge. The edges between two nine-sided faces are the attachment edges. Each belongs to a two-edge cut, since deleting $u-x$ and $y-v$ disconnects the two new vertices from the rest. The other edges separate a digon of length two from a nine-sided face. Their two faces have opposite parity. So there is no edge with the property required by Theorem 5.
