# Undoing single mergers of plane cubic maps: what Kempe chains can and cannot do, v1

*Version 1 · 25 December 2026*

## Summary

This note asks whether every connected, bridgeless, loopless plane cubic
multigraph can be reduced to the Theta graph by single mergers whose reversal
has a provably valid colouring procedure. The reduction itself always exists
([wave_to_theta-v8](wave_to_theta-v8.md)). The question is the way back:
given a Tait colouring of the smaller map, recolour it so that the deleted
edge can be put back.

The answer has four parts.

1. **A framework with hand-checkable lemmas.** The reversal of one merger
   has an exact criterion (Lemma 5, the *half switch*). It always succeeds
   when the two new edges lie in a cut of at most three edges (Lemma 6). It
   succeeds after at most one Kempe switch at a face of length four
   (Lemma 7). Wernicke's discharging argument gives an unavoidable pair of
   configurations for maps with all faces of length at least five (Lemma 9).
2. **An exact description of the obstructions.** There are three natural
   reversal procedures, each stronger than the last (Lemma 10). The
   strongest one is Kempe's 1879 method, written for Tait colourings
   (Lemma 12). At a pentagon, the information carried by its five outgoing
   edges never suffices to guarantee success, for one pentagon or for either
   configuration of Wernicke's pair (Lemma 13 and §3.5). Heawood's 1890
   objection is the interaction between Kempe chains of two colour pairs that
   share a colour.
3. **Exhaustive experiments.** The experiments cover 20,021 maps and 955,237
   mergers, split into study and validation sets, with hypotheses fixed
   before the validation; three of the five hypotheses were refuted.
   - A merger on a 20-vertex map cannot be undone from *any* colouring of
     the smaller map.
   - From 30 vertices on, mergers can be *locked*: a whole Kempe class of the
     smaller map contains no colouring that extends. This happens even at the
     centre of a Birkhoff diamond.
   - Every local selection rule tested picks a locked merger on some map.
   - Uncolouring the pentagon and switching outside never failed on any of
     the 798,915 pentagon sides tested, up to 44 vertices. It is known to fail
     on a map with 87 faces.
4. **A negative conclusion about feasibility.** Every step that can be
   proved elementary is already part of the classical theory: digons,
   triangles, quadrilaterals and short cuts. The remaining pentagon steps
   need an unavoidable set of configurations that are reducible in a sense
   strong enough for the way back. The only unavoidable set obtained here by
   hand, Wernicke's, is not reducible in any of the three senses. This study
   gives no route to an elementary proof of the Four Color Theorem. The one
   general regularity it observed (H1) implies the theorem.

| Claim | Status | Where |
| --- | --- | --- |
| A merger keeps the map in the class; lengths of the faces after it | Proved ([v8](wave_to_theta-v8.md)) | Lemma 1 |
| Parity of every colour across every cut | Proved | Lemma 3 |
| The half switch undoes a merger from exactly the good colourings | Proved | Lemma 5 |
| If the two new edges lie in a cut of at most three edges, every colouring is good | Proved | Lemma 6 |
| On a face of length four, one switch suffices | Proved | Lemma 7 |
| Every map with all faces of length at least five has a (5,5) or a (5,6) edge | Proved (discharging) | Lemma 9 |
| Success of procedure P1 implies P2, which implies P3, at a pentagon | Proved | Lemma 10 |
| P3 is Kempe's method on the dual triangulation | Proved; checked on 630 pentagons | Lemma 12 |
| Exact criterion for a good colouring after a pentagon merger | Proved (finite case table) | Lemma 11 |
| The ring of a pentagon never certifies a non-extending word | Proved | Lemma 13 |
| The same for two adjacent pentagons and for a pentagon next to a hexagon | Finite check | §3.5 |
| Kempe's argument first fails at 9 vertices, on the two triangulations that contain the Soifer graph | Finite check | §6.2 |
| Errera, Kittell, Poussin: Kempe's argument fails, Kempe classes always free the vertex | Finite check | §6.2 |
| Every merger of a colourable map is undone from some colouring of the smaller map | **False**, 20-vertex map | §6.3 |
| A merger at the centre of a Birkhoff diamond is undone inside the Kempe class of the smaller map | **False**, a 30-vertex fullerene | §6.3 |
| A locked merger needs a pentagon, or a smallest cut of at least five edges | **False** | §6.1 |
| Each of the five local selection rules tested picks only P2-safe mergers | **False** for all five | §5.1 |
| Every map of the class has a P2-safe merger (H1) | Observed on 20,021 maps; **open**; implies the Four Color Theorem | §5.2 |
| Uncolouring a pentagon never fails on 3-connected maps with at most 24 faces, all of length at least five | Finite check (exhaustive) | §4.3 |
| Uncolouring a pentagon can fail | True, map with 87 faces (unrefereed preprint, checked in the repository) | §3.6 |
| An elementary unavoidable set of single mergers that P2 or P3 always undoes | **Open** | §8 |

The tools of the experiments are in
[`ct/experiments/tait_research`](../../ct/experiments/tait_research), the
checks of the lemmas in
[`ct/tests/test_tait_research.py`](../../ct/tests/test_tait_research.py),
and the two smallest counterexamples in
[`tait-dead-merger-20.planar`](../../ct/examples/planar/tait-dead-merger-20.planar)
and
[`tait-locked-diamond-30.planar`](../../ct/examples/planar/tait-locked-diamond-30.planar).

## 1. Framework

### 1.1 The class and the merger

The class $\mathcal C$ is that of
[wave_to_theta-v8, §1](wave_to_theta-v8.md): finite, connected, loopless,
bridgeless, cubic multigraphs with a fixed drawing on the sphere. Parallel
edges are allowed. $\Theta$ has two vertices and three parallel edges. Faces
are cycles, the two sides of an edge belong to different faces, and two faces
that meet at a vertex share an edge there (v8, Lemma 1).

An edge $e=uv$ is **admissible** when its two faces are distinct and share no
other edge; equivalently, $e$ lies in no two-edge cut (v8, Lemma 4). The
**merger** across $e$ deletes $e$ and suppresses $u$ and $v$. The result is
written $G/e$. An **insertion** is the inverse: subdivide two edge
occurrences of one face and join the two new vertices inside it.

**Lemma 1** (v8, Lemmas 2 and 4). *If $G\in\mathcal C$, $G\ne\Theta$ and $e$
is admissible, then $G/e\in\mathcal C$ has two fewer vertices. The two faces
$F_1,F_2$ of $e$ become one face $M$ of length $|F_1|+|F_2|-4$. Every other
face loses one side for each of $u,v$ on its boundary. Every map of
$\mathcal C$ reaches $\Theta$ by mergers.*

If $u$ and $v$ are joined by a second edge, $e$ lies on a digon (the *digon
case*). The merger then replaces the path through $u$ and $v$ by one edge
$z$. Otherwise (the *generic case*) it creates two edges on $M$: $x$, which
replaces the path through $u$, and $y$, which replaces the path through $v$.
The two faces at the ends of $e$ that do not contain $e$ are its **end
faces**. They each lose one side.

Parity of faces changes only locally. $M$ has the parity of $|F_1|+|F_2|$,
each end face changes parity, and every other face keeps its length. The
merger can create two-edge cuts, but never a bridge (v8). Cyclic
connectivity is not preserved in general.

### 1.2 Tait colourings and Kempe switches

A **Tait colouring** gives each edge one of three colours so that the three
edges at every vertex have different colours. For colours $\alpha\ne\beta$,
the edges coloured $\alpha$ or $\beta$ form a spanning subgraph in which
every vertex has degree two. Its components are even cycles, the
**$(\alpha,\beta)$-cycles**. A **Kempe switch** exchanges $\alpha$ and $\beta$
on one of them and gives another Tait colouring. Two colourings are
**Kempe-equivalent** when a sequence of switches leads from one to the other;
the equivalence classes are **Kempe classes**.

**Lemma 2.** *Exchanging two colours everywhere is a product of Kempe
switches. Every Kempe class is therefore a union of classes of colourings
that differ only by the names of the colours.*

*Proof.* Switch every $(\alpha,\beta)$-cycle in turn. $\square$

All counts below are up to the names of the colours, which Lemma 2 makes
exact.

**Lemma 3** (parity). *Let $c$ be a Tait colouring of a cubic graph and $S$ a
set of vertices. Each colour occurs on the cut $\delta(S)$ a number of times
congruent to $|S|$, hence to $|\delta(S)|$, modulo $2$.*

*Proof.* Every vertex of $S$ has exactly one edge of colour $i$. An edge of
colour $i$ inside $S$ is counted twice and an edge of $\delta(S)$ once, so
$|S| = 2\,e_i(S) + |\delta(S)\cap c^{-1}(i)|$. Summing over the three colours
gives $3|S|\equiv|\delta(S)|$. $\square$

**Lemma 4** (deletion). *Let $G$ be cubic and $e=uv$. In every proper
3-edge-colouring of $G-e$, the vertices $u$ and $v$ miss the same colour.
Hence adding $e$ in that colour is a bijection between the proper colourings
of $G-e$ and the Tait colourings of $G$.*

*Proof.* For each colour $i$ the number of edge ends of colour $i$ is even.
Each of the $n-2$ other vertices contributes one, and $n$ is even. So $u$ and
$v$ together contribute an even number, which forces the same missing colour
at both. $\square$

### 1.3 The half switch

Let $c$ be a Tait colouring of $G'=G/e$ in the generic case. Call $c$
**good** when $x$ and $y$ lie on one $(\alpha,\beta)$-cycle with
$\{c(x),c(y)\}\subseteq\{\alpha,\beta\}$. If $c(x)\ne c(y)$ the pair is
forced; if $c(x)=c(y)$ there are two pairs to try. In the digon case every
colouring is called good.

Call a Tait colouring $c^*$ of $G$ **split at $e$** when $u$ and $v$ lie on
one cycle of the two colours other than $c^*(e)$.

**Lemma 5** (half switch).
1. *If $c$ is good, the following gives a Tait colouring of $G$. Copy the
   colours of $G'$ to $G-e$; then both edges at $u$ have colour $\alpha=c(x)$
   and both at $v$ have colour $c(y)$. Follow the $(\alpha,\beta)$-alternating
   path that leaves $u$; it ends at $v$. Exchange $\alpha$ and $\beta$ along
   it and give $e$ the third colour.*
2. *Conversely, if $c^*$ is split at $e$, exchanging the two colours on
   either arc of that cycle between $u$ and $v$, deleting $e$ and suppressing
   $u,v$ gives a good colouring of $G'$, and the half switch applied to it
   returns $c^*$.*
3. *Hence $G'$ has a good colouring if and only if $G$ has a colouring split
   at $e$.*

*Proof.* (1) In $G-e$ with the copied colours, every vertex other than $u,v$
has one edge of each colour, $u$ has two edges of colour $\alpha$, and $v$
has two edges of colour $c(y)\in\{\alpha,\beta\}$. The edges coloured
$\alpha$ or $\beta$ therefore give every vertex degree two. Their component
through $u$ is the $(\alpha,\beta)$-cycle of $c$ through $x$, with $u$
inserted; it contains $v$ because $c$ is good. Removing $u$ and $v$ splits it
into two $u$–$v$ paths. On one of them exchange $\alpha$ and $\beta$. At
every inner vertex both of its edges on the path change, so it still has one
edge of each colour. At $u$ one of the two edges changes, so $u$ sees
$\alpha$ and $\beta$; at $v$ one edge changes from $c(y)$ to the other colour
of the pair. Both miss the third colour $\gamma$, and $e$ takes $\gamma$
(Lemma 4).

(2) Reverse the steps: after the exchange both edges at $u$ have one colour
and both at $v$ have one colour, so suppression gives a colouring of $G'$. The
cycle that contained $u$ and $v$ becomes the $(\alpha,\beta)$-cycle through $x$
and $y$, so it is good.

(3) follows from (1) and (2). In the digon case the alternating path has a
single edge. $\square$

The half switch changes colours along one two-coloured path, which can be
long. Everything else in this note is a search for a good colouring before
the half switch.

## 2. Mergers that can always be undone

For the generic case let $\kappa(x,y)$ be the smallest number of edges of a
cut of $G'$ that contains both $x$ and $y$. A minimal cut is a cycle of the
dual. Here $x$ and $y$ both lie on $M$, so $\kappa(x,y)=2+d$, where $d$ is the
dual distance, avoiding $M$, between the faces across $x$ and across $y$.

**Lemma 6** (short cuts). *If $\kappa(x,y)\le3$, every Tait colouring of $G'$
is good.*

*Proof.* Let $\delta(S)$ be a cut of at most three edges that contains $x$ and
$y$. A cycle crosses every cut an even number of times. If
$\delta(S)=\{x,y\}$, Lemma 3 gives $c(x)=c(y)=\alpha$; for any $\beta$ the
$(\alpha,\beta)$-cycle through $x$ must cross back, and only $y$ remains.
If $\delta(S)=\{x,y,z\}$, Lemma 3 gives three different colours. The
$(c(x),c(y))$-cycle through $x$ must cross back, $z$ has the third colour, so
it crosses at $y$. $\square$

In $G$, $\kappa(x,y)\le3$ means that some set $T\ni u,v$ has
$|\delta_G(T)|\le3$ with one edge of $u$ and one edge of $v$ in $\delta_G(T)$:
put $u$ and $v$ into the side $S$ above. A triangle through $e$ is the basic
example. If $G$ is cyclically 4-edge-connected, every 3-edge cut isolates one
vertex $w$. Then $\kappa\le3$ means exactly that $w$ is adjacent to both $u$
and $v$, that is, $e$ lies on a triangle.

**Lemma 7** (quadrilateral). *Let $e=uv$ be a side of a face $uvwz$ of length
four, generic case. After the merger, $x$ ends at $z$, $y$ ends at $w$, and
$f=wz$ joins them. Every colouring $c$ of $G'$ is good, or becomes good after
switching the $(c(x),c(y))$-cycle through $y$.*

*Proof.* $c(f)$ differs from $c(x)$ and $c(y)$. If $c(x)=c(y)=\alpha$, the
$(\alpha,c(f))$-cycle through $x$ runs $x,f,y$, so $c$ is good. If $c(x)\ne
c(y)$ and the $(c(x),c(y))$-cycle through $x$ contains $y$, $c$ is good.
Otherwise the $(c(x),c(y))$-cycle $Y$ through $y$ avoids $x$, and avoids $f$,
whose colour is the third one. Switching $Y$ makes $c(y)=c(x)$ and keeps
$c(f)$, which is the first case. $\square$

This is also Lemma 1 of [reducible_first_even_waves-v1](reducible_first_even_waves-v1.md),
with the switch named explicitly. Digons and triangles need no switch: digon
case, and Lemma 6. Every face of length at most four has an admissible side
(same document, §2).

**Corollary 8** (classical). *A map of $\mathcal C$ without Tait colouring
and with the fewest vertices has no face of length at most four.*

*Proof.* Merge across an admissible side of such a face. The smaller map is
colourable by minimality, and Lemmas 5–7 extend its colouring. $\square$

Birkhoff's classical arguments also exclude short cuts with more than one
vertex on each side. Those arguments glue colourings of two smaller maps, so
they are not reversals of one merger, and they are not reproved here.

**Lemma 9** (Wernicke, 1904, cubic form). *If every face of $G\in\mathcal C$
has length at least five, some edge has faces of lengths $5$ and $5$, or $5$
and $6$.*

*Proof.* $G$ has no digon, so it is simple (v8, Lemma 1). Euler's formula
with $3n=2m$ gives $\sum_F(6-|F|)=12$. Give each face the charge $6-|F|$ and
let every pentagon send $1/5$ across each of its sides. Suppose no edge has
faces $(5,5)$ or $(5,6)$. A pentagon then has only neighbours of length at
least seven and ends with charge $0$. A hexagon has no pentagon neighbour and
keeps $0$. Let $|F|=k\ge7$. Two consecutive sides of $F$ meet at a vertex
whose third edge separates the two faces across them (v8, Lemma 1). If both
were pentagons, that third edge would have faces $(5,5)$, so at most one of
them is. At most $\lfloor k/2\rfloor$ of the $k$ sides of $F$ therefore
border a pentagon, so $F$ receives at most $k/10$ and ends with at most
$6-9k/10<0$. The total is at most $0$, not $12$. $\square$

## 3. Obstructions

### 3.1 Three reversal procedures

Take a merger across $e$ and a Tait colouring $c$ of $G'=G/e$.

- **P1, direct:** apply the half switch. It works exactly when $c$ is good
  (Lemma 5).
- **P2, Kempe switches in $G'$:** switch whole Kempe cycles of $G'$, any
  number of times, then apply the half switch. It works from $c$ exactly
  when the Kempe class of $c$ contains a good colouring.
- **P3, uncolour the pentagon:** when one face of $e$ is a pentagon $F$,
  uncolour its five sides. Let $H$ be the rest of $G$; the five outgoing
  edges $g_1,\dots,g_5$ of $F$ keep one end in $H$ and get a free end. Switch
  two-coloured components of $H$: cycles, or paths whose ends are free ends.
  Then colour $F$. Section 3.3 shows that this is Kempe's own method.

The merger is **P2-safe** when P2 works from every colouring of $G'$. It is
**locked** when some Kempe class of $G'$ contains no good colouring, and
**dead** when no colouring of $G'$ is good. **P3-safe** and **P3-locked** are
defined in the same way.

A pentagon is **ordinary** when its five outgoing edges are distinct and none
has both ends on it. All pentagons of the maps with faces of length at least
five tested here are ordinary.

**Lemma 10.** *At a side of an ordinary pentagon, if P1 works from $c$ then
P2 does, and if P2 works from $c$ then P3 does.*

*Proof.* The first implication is trivial. For the second, a Kempe cycle of
$G'$ meets $H$ in whole components of $H$ of the same two colours. These are
paths between outgoing edges, or one cycle inside $H$. Switching it acts on
$H$ as switching those components. The final half switch exchanges colours
along an arc of a cycle through $x$ and $y$. That arc runs alternately
through components of $H$ and through edges left of $F$, so it too meets
$H$ in whole components, and exchanging colours on it acts on $H$ as
switching them. So P2 ends with a colouring of $G$ whose restriction to $H$
lies in the class of $c|_H$, and this colouring extends into $F$.
$\square$

Both implications are strict. On maps with all faces of length at least
five only 0.84% of the mergers are undone directly from every colouring
(§4.3), and P2 fails where P3 succeeds on the 30-vertex maps of §6.3.

### 3.2 The pentagon in ring terms

Let $F=v_1\dots v_5$ be an ordinary pentagon with outgoing edges $g_i$ at
$v_i$, and merge across $v_1v_2$. Then $x$ continues $g_1$ to $v_5$, $y$
continues $g_2$ to $v_3$, and the rest of $F$ is the path $v_3v_4v_5$. The
**ring word** of a colouring is $(c(g_1),\dots,c(g_5))$. By Lemma 3 applied
to the five vertices of $F$, one colour occurs three times and the other two
once each (the **singletons**). There are 60 words. In **type A** the
singletons are on adjacent outgoing edges; there are 30 such words. A word
extends to a colouring of the sides of $F$ exactly when it is of type A
([S10, Lemma 3](reducible_first_even_waves-v1.md), and direct check).

A colouring of $G'$ is a colouring of $H$ whose word also extends to the path
$v_3v_4v_5$. With positions numbered from $g_1$, those words have their
singletons at $\{1,2\}$, $\{1,3\}$, $\{2,5\}$ or $\{3,5\}$: 24 words, of
which the 6 at $\{1,2\}$ are of type A.

**Lemma 11** (good colourings at a pentagon). *Let $c$ be a colouring of
$G'$, with triple colour $a$. If the singletons are at $\{1,2\}$, $c$ is good.
Otherwise $c$ is good if and only if $H$ contains a two-coloured path from
$g_1$ to $g_2$ in one of these pairs:*

| Singletons | Colours of $x,y$ | Links inside $v_3v_4v_5$ | Good iff $H$ joins $g_1$ to $g_2$ in |
| --- | --- | --- | --- |
| $\{1,3\}$ | $b, a$ | $g_1$–$g_5$, $g_2$–$g_4$ for pair $(a,b)$ | $(a,b)$ |
| $\{2,5\}$ | $a, b$ | $g_2$–$g_3$, $g_1$–$g_4$ for pair $(a,b)$ | $(a,b)$ |
| $\{3,5\}$ | $a, a$ | $(a,b)$: $g_2$–$g_3$, $g_1$–$g_4$; $(a,c)$: $g_2$–$g_4$, $g_1$–$g_5$ | $(a,b)$ or $(a,c)$ |

*Proof.* At $v_3$ the colours of $g_2$ and $g_3$ force the colour of
$v_3v_4$, and at $v_5$ the colours of $g_5$ and $g_1$ force $v_4v_5$. This
gives the links of the table. For $\{1,2\}$ the path $x,v_4v_5,v_3v_4,y$ is
two-coloured, so $c$ is good. In the other rows the four outgoing edges of
the pair are joined in pairs by the links inside and by paths of $H$. The
paths of $H$ cannot cross, so they pair the four edges in one of two ways.
One way closes a single cycle through $g_1$ and $g_2$; the other closes two
cycles, one through each. $\square$

When the half switch at a type-B word is done along the arc through $H$, it
switches the path of $H$ from $g_1$ to $g_2$. This moves one singleton by one
position and gives a type-A word.

### 3.3 Kempe's method is P3

Let $T$ be the triangulation dual to $G$ and $w$ the vertex dual to $F$.

**Lemma 12** (dictionary). *Tait colourings of $H$ and proper 4-colourings of
$T-w$, both up to names, correspond bijectively. A ring word is of type A if
and only if the five neighbours of $w$ use at most three colours. Kempe
classes correspond to Kempe classes.*

*Proof.* Use as colours the non-zero elements of the Klein group
$V=\mathbb Z_2^2$. A colouring $\varphi$ of the faces of $G$ other than $F$
colours each edge of $H$ by the sum of the colours of its two faces. At a
vertex the three faces are pairwise adjacent, so the three sums are distinct
and non-zero. Conversely, a Tait colouring of $H$ determines the face colours
up to adding a constant. Going around a vertex the three edge colours sum to
$0$. Going around $F$ the five ring colours sum to $a+a+a+b+c=a+b+c=0$, by
Lemma 3. The
$24$ permutations of $V$ are the maps $v\mapsto Av+t$; translations do not
change edge colours, and the six linear maps permute the three edge colours.
This gives the bijection up to names.

The neighbours $N_0,\dots,N_4$ of $w$ satisfy $N_i=N_{i-1}+c(g_i)$. With the
singletons adjacent, the increments $a,a,a,b,c$ visit three colours. With
them apart, the increments $a,b,a,c,a$ visit all four.

A vertex Kempe change on a $\{p,q\}$-component $R$ adds $p+q$ to the colours
of the faces in $R$. Edges inside or outside $R$ keep their colour. An edge
between $R$ and its complement has one of the two colours other than $p+q$,
and these two colours are exchanged. At a vertex of $H$ on such an edge, a
short case check on the third face shows that the boundary continues along
the other edge of the same pair. The boundary of $R$ is therefore a union of
whole components of $H$, and the change is a product of switches.
Conversely, switching one component $K$ of colours $\zeta_1,\zeta_2$ adds
$\delta=\zeta_1+\zeta_2$ to the faces on one side of $K$, or of $K$ with
the hole $F$ when $K$ ends on the ring. On that side this exchanges
$0\leftrightarrow\delta$ and $\zeta_1\leftrightarrow\zeta_2$, and no
$\{0,\delta\}$- or $\{\zeta_1,\zeta_2\}$-component crosses $K$, because
their edges have colour $\delta$. So it is a product of vertex Kempe
changes. $\square$

On every ordinary pentagon of every triangulation with 6 to 10 vertices (630
cases), the two programs give the same class sizes and the same "frees $w$"
flag for each class.

### 3.4 Heawood's objection

In vertex form, Kempe's 1879 argument names the neighbours
$p_1,\dots,p_5$ so that they read $a,b,c,d,b$.

- Step A: if $p_1$ and $p_3$ are in different $(a,c)$-chains, switch one;
  $a$ is freed.
- Step B: the same for $p_1,p_4$ and $(a,d)$.
- Step C: otherwise switch, simultaneously, the $(b,d)$-chain of $p_2$ and
  the $(b,c)$-chain of $p_5$. Kempe claimed this frees $b$.

Heawood (1890) observed that the two chains of step C share the colour $b$.
They can meet or touch, and then the simultaneous switch is not a colouring.
`kempe_argument.py` classifies the failures as `C-overlap` (a common vertex)
and `C-clash` (adjacent vertices end with one colour).

In Tait form the same interaction is between the paths of $H$ of two pairs
that share a colour, such as $(a,b)$ and $(a,c)$. They share edges of colour
$a$, so switching one pair rearranges the paths of the other. The ring word
records only how each pair pairs off its own outgoing edges. The next lemma
shows that this information, one pair at a time, never suffices.

### 3.5 The ring never decides

**Lemma 13.** *For every type-B ring word and every pair of colours, some
non-crossing pairing of the outgoing edges of those colours makes every
switch of a non-empty set of paired paths end at a type-B word. Hence the
Birkhoff–Heesch iteration, started from the type-A words, adds no word.*

*Proof.* Rotations, reflections and renamings act transitively on the 30
type-B words and preserve the type, so it suffices to take
$w=(b,a,c,a,a)$, with singletons at positions 1 and 3.
- Pair $(a,b)$, positions $1,2,4,5$, pairing $\{1\text{–}5,\ 2\text{–}4\}$:
  the three switches give $(a,a,c,a,b)$, $(b,b,c,b,a)$ and $(a,b,c,b,b)$,
  with singletons at $\{3,5\}$, $\{3,5\}$ and $\{1,3\}$.
- Pair $(a,c)$, positions $2,3,4,5$, pairing $\{2\text{–}5,\ 3\text{–}4\}$:
  they give $(b,c,c,a,c)$, $(b,a,a,c,a)$ and $(b,c,a,c,c)$, with singletons
  at $\{1,4\}$, $\{1,4\}$ and $\{1,3\}$.
- Pair $(b,c)$, positions $1,3$: the only switch gives $(c,a,b,a,a)$.

All are of type B. $\square$

The same iteration for whole configurations is a finite check
(`ring.ring_closure`). For **two adjacent pentagons** (8 vertices, 6 outgoing
edges), 183 words satisfy parity and 75 extend inside. The iteration reaches
87, so **96 words are never certified**. For **a pentagon next to a
hexagon** (9 vertices, 7 outgoing edges), 546 words satisfy parity, 156
extend, and the iteration adds none: **390 are never certified**. The totals
183 and 546 match those of
[reducible_first_even_waves-v1](reducible_first_even_waves-v1.md). The
Birkhoff diamond, which adds two end pentagons to the first configuration,
is reducible in this sense (same document, §4).

So neither configuration of Wernicke's Lemma 9 can be certified from the
data on its boundary, even when it is uncoloured completely.

### 3.6 Which obstructions really occur

Lemma 13 says only that the boundary data do not decide. Whether a lock
occurs depends on the map outside. The experiments of §4 give the following
picture.

- **P1 obstructions are common.** On maps with all faces of length at least
  five, 99.16% of the mergers have some colouring of the smaller map that is
  not good. On the large precoloured maps of §4.4, the given colouring is not
  split at 40% of the admissible edges.
- **P2 locks are rare but real.** They occur on 2,230 of 675,207 mergers on
  maps with all faces of length at least five (0.33%). Apart from the dead
  merger below, the smallest are on 30-vertex fullerenes. A locked class has
  6, 12, 24, 36, 48, 72, 96 or 192 colourings, always a multiple of 6.
- **One merger is dead.** It is on a 20-vertex map: no colouring of the
  smaller map is good, so no recolouring inside the smaller map undoes it
  (§6.3).
- **No P3 lock on small maps.** None was found on any pentagon of any
  3-connected map with at most 24 faces, all of length at least five, nor at
  any vertex of degree five of any triangulation with at most 11 vertices
  (§6.2).
- **A P3 lock at 87 faces.** It occurs on a map from Righi's preprint, which
  has not been refereed; the repository checks it
  ([S10 §7, Proposition 6](reducible_first_even_waves-v1.md)). By Lemma 12 it
  is a triangulation in which Kempe changes cannot free a vertex of degree
  five.

### 3.7 Which properties influence the obstructions

The lock rate of P2 by structural feature, over all 675,207 mergers on maps
with all faces of length at least five (study and validation sets together):

| Feature | Mergers | Locked |
| --- | ---: | ---: |
| faces (5,5) | 221,676 | 0.16% |
| faces (5,6) | 220,870 | 0.39% |
| faces (5,7) | 93,605 | 0.28% |
| faces (5,8) | 31,880 | 0.51% |
| faces (5,9) | 7,826 | 0.83% |
| faces (6,6) | 48,252 | 0.43% |
| faces (6,7) | 32,861 | 0.68% |
| centre of a Birkhoff diamond | 53,111 | 0.28% |
| not a diamond centre | 622,096 | 0.33% |
| $\kappa=4$ | 818 | 1.59% |
| $\kappa=5$ | 579,048 | 0.30% |
| $\kappa=6$ | 89,258 | 0.55% |
| merged face even | 385,093 | 0.25% |
| merged face odd | 290,114 | 0.43% |
| no odd face among the four around $e$ | 3,537 | 1.10% |
| one odd face among the four | 45,773 | 0.21% |
| nearest other odd face at dual distance 1 from $M$ | 673,727 | 0.33% |
| nearest other odd face at dual distance 2 from $M$ | 1,480 | 1.69% |

- **Short cuts decide.** $\kappa\le3$ never locks (Lemma 6). Every other
  value of $\kappa$ observed locks somewhere.
- **Local features do not decide.** Face lengths, parity, the number of odd
  faces nearby and the distance to the nearest odd face shift the rate by
  factors of two to five, but every class above contains locked mergers.
  An even merged face is a little safer, which agrees with the even waves of
  S6–S10. Lemma 11 says what decides: whether a path of $H$ joins $g_1$ to
  $g_2$, a global property.
- **Growth far away keeps a lock.** By
  [S10, Lemma 7](reducible_first_even_waves-v1.md), replacing a vertex far
  from the pentagon by a larger piece keeps a lock. No radius of local
  structure can therefore exclude locks.

## 4. Experiments

### 4.1 Tools

The tools of [`ct/experiments/tait_research`](../../ct/experiments/tait_research)
share no code with the main program, so that they check it independently.

- `plane_cubic.py`: rotation systems, faces, mergers, insertions, dual
  distances and $\kappa$.
- `tait.py`: colourings, Kempe cycles, the half switch and searches.
- `kempe_classes.c`: enumerates all Tait colourings of a graph up to names
  and joins them into Kempe classes. It counts the good colourings of each
  class, or, in ring mode, lists the ring words of each Kempe class of $H$.
- `ring.py`: pentagon rings, Lemma 11 and the Birkhoff–Heesch iteration.
- `study.py`, `classical.py`, `kempe_argument.py`, `precoloured.py` and
  `procedure.py`: the experiments.

The C program and the Python implementation agree on 2,329 mergers of random
maps and on 36 pentagon rings. The test file checks Lemmas 3, 5, 6 and 7 on
random maps, together with the stored counterexamples and Lemma 13.

### 4.2 Sets, and hypotheses fixed in advance

The **study sets** are the duals of all triangulations with 4–11 vertices
(1,555 maps, 4–18 vertices), and those with minimum degree five and 12–19
vertices (45 maps, 20–34 vertices, all faces of length at least five). These
were examined first. The following hypotheses were then written down, before
any validation run (25 December 2026, 17:36). They are quoted in the
notation of this note; the record used "level 1" for P2 and "level 2" for
P3.

- **H1** Every map other than $\Theta$ has a P2-safe merger.
- **H2** No merger is dead.
- **H3** Every locked merger has a pentagon among its two faces and
  $\kappa\ge5$.
- **H4** No P3 lock exists on maps with all faces of length at least five
  and at most 38 vertices.
- **H5** Locked classes are small: six colourings in the four cases
  inspected.

The **validation sets** were run afterwards:

- the duals of all 7,595 triangulations with 12 vertices;
- all maps with all faces of length at least five and 20–24 faces (10,276
  maps, 36–44 vertices);
- 400 maps grown at random from $\Theta$ by insertions;
- 150 maps grown at random from the 24-vertex fullerene by insertions that
  keep every face at least five long.

### 4.3 Results

| Set | Role | Maps | Vertices | Mergers | Direct | P2-safe, not direct | Locked | Dead | Maps without a P2-safe merger | Pentagon sides (P3) | P3-locked |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `study_all` | study | 1555 | 4–18 | 40731 | 23298 | 17433 | 0 | 0 | 0 | | |
| `study_f5` | study | 45 | 20–34 | 2160 | 188 | 1946 | 26 | 0 | 0 | 2925 | 0 |
| `valid_all` | validation | 7595 | 20 | 227850 | 125844 | 102005 | 0 | 1 | 0 | | |
| `valid_f5` | validation | 265 | 36–38 | 14886 | 150 | 14686 | 50 | 0 | 0 | 18575 | 0 |
| `valid_f5_22` | validation | 651 | 40 | 39060 | 269 | 38662 | 129 | 0 | 0 | 47390 | 0 |
| `valid_f5_23` | validation | 2070 | 42 | 130410 | 896 | 129134 | 380 | 0 | 0 | 155595 | 0 |
| `valid_f5_24` | validation | 7290 | 44 | 481140 | 3536 | 476139 | 1465 | 0 | 0 | 564885 | 0 |
| `valid_rnd` | validation | 400 | 4–42 | 11449 | 6889 | 4560 | 0 | 0 | 0 | | |
| `valid_rnd5` | validation | 150 | 26–40 | 7551 | 615 | 6756 | 180 | 0 | 0 | 9545 | 0 |
| total | | 20021 | | 955237 | 161685 | 791321 | 2230 | 1 | 0 | 798915 | 0 |

The `f5` sets are exhaustive. They contain every 3-connected map whose
faces all have length at least five and that has at most 24 faces, up to
isomorphism; plantri generates the dual triangulations. Maps with a
two-edge cut are not in them; the random sets contain some.

### 4.4 One colouring versus its Kempe class

For maps up to 44 vertices, every statement above concerns **all**
colourings and **whole** Kempe classes, because both are enumerated. For
large maps they cannot be, and only one colouring can be examined.

On five of the coloured maps of
`maps_3000_maps_of_8000_faces.colored.planar` (about 16,070 vertices each,
all faces of length at least five), the colouring written by the main
program is split at 59.8% of the 120,540 admissible edges. By the two faces
at the edge:

| Faces | (5,5) | (5,6) | (5,7) | (5,8) | (5,9) | (6,6) | (6,7) | (6,8) | (7,7) | (8,8) | (9,9) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| split | 0.708 | 0.644 | 0.617 | 0.598 | 0.586 | 0.590 | 0.557 | 0.520 | 0.507 | 0.419 | 0.407 |

The parity of the merged face makes little difference (0.606 even, 0.589
odd).

These figures are **observations about one colouring per map**. They say
how often that colouring could be the direct result of undoing a merger.
They say nothing about the other colourings or about the Kempe classes of the
smaller maps. The decreasing trend agrees with the exhaustive data: locks
are rarest at (5,5).

## 5. Toward a constructive procedure

### 5.1 Selection rules

What is proved gives a partial deterministic rule. Merge across an
admissible side of a face of length at most four, preferring edges with
$\kappa\le3$. Every such step is undone directly or after one switch
(Lemmas 5–7). When every face has length at least five, Lemma 9 guarantees a
(5,5) or (5,6) edge. Nothing is proved about which one to take.

Five rules read only the lengths of the four faces around the edge, with
ties broken by edge number:

| Rule | Preference |
| --- | --- |
| `short` | the shortest faces at the edge, then the shortest end faces |
| `long` | a side of a pentagon whose other face is longest |
| `diamond` | the centre of a Birkhoff diamond, then as `short` |
| `pent-long-ends` | as `long`, then the longest end faces |
| `odd-merged` | an odd merged face, then the shortest faces |

On the exhaustive sets with all faces of length at least five, each rule's
first choice is locked on some maps. The table counts the maps where some
tied first choice is locked, and in brackets those where every tied first
choice is locked:

| Rule | `study_f5` | `valid_f5` | `valid_f5_22` | `valid_f5_23` | `valid_f5_24` | `valid_rnd5` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 1 (1) | 2 (2) | 14 (1) | 19 (1) | 76 (4) | 4 (4) |
| `long` | 2 (0) | 4 (1) | 12 (1) | 24 (1) | 132 (8) | 19 (1) |
| `diamond` | 1 (1) | 2 (2) | 14 (1) | 19 (1) | 76 (4) | 4 (4) |
| `pent-long-ends` | 2 (0) | 2 (0) | 6 (2) | 14 (5) | 46 (2) | 18 (2) |
| `odd-merged` | 2 (0) | 8 (0) | 35 (0) | 61 (0) | 284 (0) | 19 (0) |

Even `odd-merged`, never locked for every tied choice, is locked for some
tie on 409 maps, so the input order decides. Every configuration of face
lengths that occurs often contains locked mergers (§3.7). No criterion
built from these lengths separates safe mergers from locked ones.

### 5.2 The rule that the data suggest

**H1** (every map has a P2-safe merger) held on all 20,021 maps. On the
10,471 maps with all faces of length at least five it holds even among the
(5,5) and (5,6) edges. The smallest share of P2-safe mergers on one map was
27 of 45, on a 30-vertex fullerene.

**Proposition 14.** *H1 implies the Four Color Theorem.*

*Proof.* Induct on the number of vertices, by Lemma 1 and Tait's
equivalence. If $G\ne\Theta$, choose a P2-safe merger. $G/e$ has a colouring
by induction; its Kempe class contains a good colouring, and Lemma 5 extends
it. $\Theta$ is coloured. $\square$

H1 is therefore at least as hard as the theorem. Proving it means showing
that every map contains one of a list of recognisable situations, each
always undone: an unavoidable set of reducible configurations. The single
merger with P2 is not such a list. Locks occur in every frequent
configuration, and at the diamond, which is reducible under P3.

### 5.3 Recolouring procedures

The procedural alternative is to search for a good colouring whenever the
direct step fails. Each procedure has a known limit.

- **P2** is exhausted on the locked classes: from 20 vertices for the dead
  merger, from 30 for locks.
- **P3** is exhausted on Righi's map.
- **Leaving the Kempe classes** means recolouring a larger region from
  scratch. That works only when the region is reducible, which again needs a
  list of configurations, or uses the colourability of the region, which is
  what is to be proved.

`procedure.py` measures what a bounded procedure does in practice. It reduces
to $\Theta$ with one of the rules `short`, `long` or `diamond`. It then
recolours with:

1. the half switch;
2. switches of cycles through $x$ or $y$, at most 4 deep;
3. a breadth-first search of the Kempe class, at most 400 colourings;
4. P3, at most 4,000 colourings of $H$.

| Maps | Runs | Steps per run | Steps undone directly | Other steps |
| --- | ---: | ---: | --- | --- |
| grown from $\Theta$, 100/200/400 vertices, 10 each | 90 | 49–199 | 89.6–89.8% | almost all by stage 2 at depth 1; stage 3 three times |
| grown with all faces at least five, 100/200/400 vertices, 10 each | 90 | 49–199 | 78.2–79.3% | stage 2 up to depth 3; stage 3 four times; stage 4 once |
| the 87-, 27- and 192-face maps of the repository | 9 | 24–189 | 73–79% | stage 4 once on the 87-face map with `short` and `diamond`; stage 3 once on the 27-face map with the same rules |

All 189 runs recoloured their maps. A failure within these budgets would not
have proved a lock, and none occurred. On the 87-face map, the colouring
that reached the critical pentagon was not the locked one, as S10 also
observed.

## 6. Validation and counterexamples

### 6.1 The hypotheses after validation

| Hypothesis | Study | Validation | Outcome |
| --- | --- | --- | --- |
| H1 every map has a P2-safe merger | 1600/1600 | 18,421/18,421 | holds on every map tested; open |
| H2 no merger is dead | 42,891/42,891 | 1 dead in 912,346 | **false** |
| H3 locks need a pentagon and $\kappa\ge5$ | 26/26 | 525 locked or dead mergers between two faces of length at least six, 13 with $\kappa=4$ | **false** in both parts |
| H4 no P3 lock up to 38 vertices | 0/2,925 | 0/795,990 sides, up to 44 vertices | holds, extended to 44 vertices |
| H5 locked classes have six colourings | 4 cases | sizes 6 to 192 | **false** as stated; all multiples of 6 |

### 6.2 Classical counterexamples to Kempe's argument

`kempe_argument.py` runs Kempe's argument (§3.4) on every colouring of $T-w$
that blocks a vertex $w$ of degree five. It also searches the whole Kempe
class of each failure, as in P3. `classical.py` repeats this on the classical
graphs, which it first checks to be triangulations, and then studies their
cubic duals.

**All triangulations with at most 11 vertices.** Step C never fails up to 8
vertices. It first fails at 9 vertices, on two triangulations:

- the Fritsch graph (the triaugmented triangular prism: 9 vertices, 21
  edges, degrees $5^64^3$);
- the triangulation obtained from it by flipping one edge.

Both contain the Soifer graph, which is the Fritsch graph minus an edge. At
10 and 11 vertices step C fails on 10 and 71 triangulations. In **every**
blocking colouring the Kempe class contains a colouring that frees $w$.

| Graph | Vertices | Blocking colourings, all vertices of degree 5 | Step C fails (overlap / clash) | Sequential variant fails | Classes that never free $w$ | Dual: mergers locked under P2 | Dual: P3 locks |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| Fritsch | 9 | 36 | 0 / 18 | 12 | 0 | 0 of 21 | 0 |
| Poussin | 15 | 222 | 4 / 2 | 0 | 0 | 0 of 39 | 0 |
| Errera | 17 | 520 | 30 / 90 | 80 | 0 | 0 of 45 | 0 |
| Kittell | 23 | 3170 | 169 / 192 | 187 | 0 | 4 of 63 | 0 |

The adjacency data of the Errera, Kittell and Poussin graphs come from
SageMath (`sage/graphs/generators/smallgraphs.py`). The Fritsch graph is the
only 9-vertex triangulation with its degrees. On every pentagon of the four
duals, $H$ has a single Kempe class, and it contains type-A words.

These graphs refute **Kempe's argument**, not **Kempe's method**: a longer
sequence of switches always succeeds on them. A failure of the method itself
(a P3 lock) needs a much larger map. None occurs on any map checked
exhaustively (every triangulation with at most 11 vertices, and every
3-connected map with at most 24 faces whose faces all have length at least
five); Righi's map has 87 faces. Kittell's dual shows that the single merger with P2 is weaker
than Kempe's method: 4 of its 63 mergers are locked under P2 while P3 never
fails on it.

### 6.3 New counterexamples

**A dead merger on 20 vertices**
([`tait-dead-merger-20.planar`](../../ct/examples/planar/tait-dead-merger-20.planar)).

- **The map.** It has two hexagons $F_0,F_3$ sharing the edge $e$ between
  vertices 1 and 2, two quadrilaterals at the ends of $e$, and eight
  pentagons.
- **Its colourings.** It has 12 Tait colourings up to names, in one Kempe
  class. In each of them the two colours other than $c(e)$ form exactly two
  cycles, and the ends of $e$ lie on different ones: either 4 and 16
  vertices, where the short cycle is one of the quadrilaterals, or 10 and 10.
- **The smaller map.** $G/e$ has 6 colourings in one class, and none is good.
- **What fails.** The implication "$G$ and $G/e$ colourable $\Rightarrow$
  some colouring of $G/e$ extends by the half switch". By Lemma 5 this is
  equivalent to "some colouring of $G$ is split at $e$".
- **Consequence.** No rule may treat every admissible merger as reversible.
  A rule that removes short faces first never chooses this edge.

The other 29 mergers of this map are P2-safe.

**A locked Birkhoff diamond on 30 vertices**
([`tait-locked-diamond-30.planar`](../../ct/examples/planar/tait-locked-diamond-30.planar)).

- **The map.** A fullerene with 12 pentagons and 5 hexagons. The edge
  between vertices 3 and 4 has pentagons on both sides and at both ends.
- **The smaller map.** $G/e$ has 35 colourings in two Kempe classes, of 29
  and 6. The class of 6 contains no good colouring.
- **What fails.** The implication "the diamond is reducible, so its merger
  is undone by Kempe switches". The reducibility of the diamond allows
  uncolouring the whole disc and switching outside it (P3 and beyond). The
  merger with P2 keeps the remaining vertices of the disc coloured and
  switches only whole cycles.

Two of the three fullerenes with 30 vertices have locked mergers.

**Locks without a pentagon, and with $\kappa=4$.** In the validation sets,
525 locked or dead mergers lie between two faces of length at least six:
the dead merger itself, and for example (6,6) with end faces 5 and 6 at 36
vertices. 13 have $\kappa=4$, for example (6,6) with end faces 7 and 7 at
38 vertices. P2 fails between longer faces as well; pentagons matter
because Lemma 9 forces the choice to be made at them.

**Local rules.** Each rule of §5.1 picks a locked merger on some map with 30
to 44 vertices.

### 6.4 Random maps of increasing size

Random insertions from $\Theta$ give maps with many short faces, and the
reduction stays almost entirely in the proved part of the rule. Insertions
that keep every face at least five long stress the pentagon steps: 21–22%
of their steps need a search. Neither family produced a lock that a bounded
search could not leave (§5.3), at 100 to 400 vertices. On the colourings
actually produced from $\Theta$, locks are not met in practice. This is an
observation about the colourings that the procedure produces, not about the
Kempe classes.

## 7. Status of every statement

**Proved by hand.**

- Lemma 1: from v8.
- Lemmas 2–7: parity, deletion, the half switch, short cuts, quadrilateral.
- Corollary 8.
- Lemma 9: Wernicke.
- Lemma 10: the order of P1, P2, P3.
- Lemma 11: a finite case table.
- Lemma 12: the dictionary with Kempe's vertex method.
- Lemma 13: one orbit.
- Proposition 14: H1 implies the Four Color Theorem.

**Finite checks by computer.** Each is reproducible, and Python and C agree
where both apply.

- The P2/P3 classification of every merger and pentagon side in the sets of
  §4.3, including the exhaustive classes up to 24 faces.
- The two counterexamples of §6.3.
- The ring iterations for two adjacent pentagons and for pentagon–hexagon.
- Kempe's argument on all triangulations up to 11 vertices and on the four
  classical graphs.
- The dictionary on 630 pentagons.

**Experimental observations.** These concern particular colourings or
bounded searches.

- The split fractions on large maps (§4.4).
- The runs of §5.3 and §6.4.

**Working hypotheses**, held on all data, unproved:

- H1, and its restriction to (5,5) and (5,6) edges;
- "no P3 lock below some size between 25 and 87 faces".

**Conjecture** suggested by the data, unproved and independent of H1:

- every locked class has a multiple of 6 colourings (observed sizes 6 to
  192).

**Counterexamples.**

- H2 (dead merger).
- "diamond ⇒ P2-safe".
- H3.
- H5 as stated.
- The five local rules.
- Kempe's argument (at 9 vertices and on the classical graphs).
- P3 safety in general (Righi's map, by the repository's check of an
  unrefereed preprint).

**Unproved implications.** Each of these steps is missing for an
elementary proof along these lines:

1. that some unavoidable set of single mergers (or configurations) is P2- or
   P3-reducible;
2. that the colourings arriving from $\Theta$ avoid locked classes (this is
   true on every map tested, but no invariant explains it);
3. any bound on the size of the search that P2 or P3 needs.

## 8. Conclusion: feasibility of an elementary constructive proof

The method splits cleanly into two parts.

- **What elementary arguments settle.** A merger across a short face, or
  inside a cut of at most three edges, is always undone, with at most one
  Kempe switch. These are the steps that the classical theory also settles by
  hand.
- **What they do not.** When every face has length at least five, Wernicke's
  argument forces a pentagon next to a pentagon or a hexagon. At such a step:
  - the boundary data never decide (Lemma 13, §3.5);
  - Kempe switches inside the smaller map can be locked from 30 vertices, in
    every frequent configuration of face lengths, the diamond included;
  - a merger can be impossible to undo from any colouring (20 vertices);
  - Kempe's own method, which uncolours the pentagon, can be locked
    (87 faces).

The only way known to close this gap is the one every proof of the theorem
takes. It needs an unavoidable set of configurations, each reducible under a
procedure such as P3 extended to the whole configuration. The known sets
(Appel–Haken; Robertson, Sanders, Seymour and Thomas with 633
configurations; Steinberger's 2,822 in S12) are verified by computer. This
study found no smaller elementary set. Its strongest regularity, H1, holds
on every map tested and is a strengthening of the theorem.

The negative results are rigorous where they matter.

- **Proved by hand.** Lemma 13 proves that the pentagon steps cannot be
  certified locally by Kempe-chain arguments.
- **Explicit finite checks.** The dead merger and the locked diamond show
  that the single-merger reversal fails for reasons beyond Heawood's original
  example: one map admits no reversal at all, and another is locked at a
  configuration that is reducible by other means.

An elementary constructive proof would have to supply what these results
show to be missing:

- either an elementary unavoidable set of configurations with an elementary
  reducibility proof;
- or an invariant of the colourings produced on the way back from $\Theta$
  that keeps them out of locked classes.

The data are compatible with the second: no run of §5.3 was stopped, since
P3 or a smaller search always found a way out, but nothing here proves it.

## 9. Reproducing the results

From `ct/`, with `PY=../.venv/bin/python` and
`T=experiments/tait_research`. The scripts build plantri from
`plantri/plantri55_modified/plantri.c` and the C program under
`debug/tait_research` unless `PLANTRI` names a plantri binary.

```bash
$PY -m pytest tests/test_tait_research.py -q
$PY $T/study.py all 4 11 --tag study_all
$PY $T/study.py f5 12 19 --tag study_f5 --pentagons
$PY $T/study.py all 12 12 --tag valid_all
$PY $T/study.py f5 20 21 --tag valid_f5 --pentagons
$PY $T/study.py f5 22 22 --tag valid_f5_22 --pentagons
$PY $T/study.py f5 23 23 --tag valid_f5_23 --pentagons
$PY $T/study.py f5 24 24 --tag valid_f5_24 --pentagons
$PY $T/study.py growth 400 20 --seed 101 --tag valid_rnd
$PY $T/study.py growth 150 8 --min-face 5 --seed 202 --tag valid_rnd5 --pentagons
$PY $T/classical.py
$PY $T/precoloured.py maps_3000_maps_of_8000_faces.colored.planar --maps 5
$PY $T/procedure.py --family growth --sizes 100 200 400 --count 10 --seed 11
$PY $T/procedure.py --family growth5 --sizes 100 200 400 --count 10 --seed 12
for f in s10-blocked-pentagon-87 s10-inner-switch-27 s11-open-step-192; do $PY $T/procedure.py --family file --file examples/planar/$f.planar; done
```

The pentagon part of `study_f5` was first run separately on the same graphs;
`--pentagons` repeats it. The results are written to `debug/tait_research/`
as CSV. The largest set (`valid_f5_24`) takes about eight minutes.

## 10. References

- A. B. Kempe, *On the geographical problem of the four colours*, Amer. J.
  Math. 2 (1879).
- P. J. Heawood, *Map-colour theorem*, Quart. J. Pure Appl. Math. 24 (1890).
- P. G. Tait, *Remarks on the colouring of maps*, Proc. Roy. Soc. Edinburgh
  10 (1880).
- P. Wernicke, *Über den kartographischen Vierfarbensatz*, Math. Ann. 58
  (1904).
- G. D. Birkhoff, *The reducibility of maps*, Amer. J. Math. 35 (1913).
- R. Fritsch and G. Fritsch, *The Four-Color Theorem*, Springer, 1998 (the
  Fritsch graph).
- E. Gethner et al., *How false is Kempe's proof of the Four Color Theorem?
  Part II*, Involve 2 (2009) (the Soifer graph).
- N. Robertson, D. P. Sanders, P. Seymour, R. Thomas, *The four-colour
  theorem*, J. Combin. Theory Ser. B 70 (1997).
- M. A. Righi, *A planar triangulation in which Kempe changes cannot always
  free a vertex of degree five*, preprint, December 2026, not refereed; used
  through [S10 §7](reducible_first_even_waves-v1.md).
- In this repository: [wave_to_theta-v8](wave_to_theta-v8.md) (the
  reduction), [reducible_first_even_waves-v1](reducible_first_even_waves-v1.md)
  (S10: short faces, ring words, the diamond, the 87-face map),
  [reconstruction_from_even_waves-v4](reconstruction_from_even_waves-v4.md)
  (rotations at a pentagon), [certified_even_waves-v1](certified_even_waves-v1.md)
  and [short_separating_cycles-v1](short_separating_cycles-v1.md) (S11 and
  S12, which use computer-verified catalogues and are therefore outside the
  tools allowed here).
