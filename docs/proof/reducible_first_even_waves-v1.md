# Reducible-first even waves: the S10 strategy, v1

S9 always reduces a map to Theta, but its recoloring usually stops soon after
it leaves Theta. S10 changes the choice of the merged faces so that every
deleted edge lies on a face of length at most five, and it adds the inverse
rules that this choice needs. S9 is unchanged.

| Claim | Status |
| --- | --- |
| A deletion on a face of length 2, 3 or 4 can be undone for every coloring | Proven, §2 |
| A deletion at the center of a Birkhoff diamond can be undone for every coloring | Proven with a finite computation, §4 |
| When all faces have length at least five, an even step on a pentagon exists | Proven, §3 |
| S10 always reaches Theta | Proven, §3 |
| The pentagon rotation leaves its blocked colorings or closes exactly | Proven, §4 |
| A map whose S10 trace has no open pentagon step is always recolored | Proven, §5 |
| S10 recolored every map tested, in every input order tested | Observed, §6 |
| One inner switch always leaves a closed rotation | **False**: a map with 87 faces, §7 |
| An open pentagon step can be undone for every coloring | **False**, even when S10 chooses the step, §7 |
| S10 recolors every map | **Open.** No map where it stops is known, §7 |

An *open pentagon step* deletes a side of a pentagon that is not the center
of a diamond. It is the only place where S10 can stop, so the last line is
exactly what separates these results from a proof of the Four Color Theorem.

## 1. Why the S9 recoloring stops

Let $e=uv$ be the edge deleted by a merger. After suppression, $u$ lies on a
replacement edge of color $x$ and $v$ on one of color $y$. To put $e$ back
with a color $c\notin\{x,y\}$, the other two colors must be exchanged on one
arc of a two-colored cycle between $u$ and $v$. Therefore the direct inverse
exists exactly in these cases:

- $x\ne y$, and both replacement edges lie on the same $xy$ cycle;
- $x=y$, and both lie on the same $xs$ cycle for some color $s\ne x$.

S9 stops when the two replacement edges lie on **different** two-colored
cycles. Call a deletion *hard* when both faces beside the edge have length at
least five at that moment.

**Observations.**

1. *Which moves.* I replayed 13 S9 traces and repaired each block with random
   Kempe switches, to see the later moves too. Single mergers with a
   quadrilateral never blocked (0 of 2062). With a shorter face of length
   6, 8, 10 and 12, the direct inverse failed in 46%, 51%, 42% and 39% of the
   cases. For two triangles, two pentagons, and a triangle with a pentagon it
   failed in 48%, 62% (8 cases only) and 48%. S9 has a further rule for the
   two triangles. Separate cycles caused all 909 single failures. This was a
   one-off measurement: the script is not in the repository, and in 4 traces
   the random repair gave up before the end.
2. *How many.* The number $H$ of hard deletions, read from the trace before
   any coloring, predicts the outcome:

   | $H$ in the S9 trace | 0 | 1 | 2 | 3 | 4 | 5 | 6 | ≥ 7 |
   | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
   | All 49 566 3-connected maps with 13 faces | 100% | 45.5% | 24.9% | 14.7% | 2.9% | – | – | – |
   | 1400 random maps with 14–40 faces | 100% | 62% | 45% | 24% | 13% | 7% | 8% | 0.5% |

   A double merger counts one deletion per edge. S9 makes many hard deletions,
   769 on `waterworld-3`, so completion is out of reach on large maps.

**Hypothesis.** Hard deletions act like roughly independent trials, so the
completion rate falls geometrically with $H$. The tables are consistent with
this, but nothing here proves it.

### What the colored maps show

For every edge of 40 colored maps of about 8000 faces I tested whether
deleting it would carry the known coloring down to the smaller map.

| Shorter face at the edge | 5 | 6 | 7 | 8 | ≥ 9 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Edges that pass | 64.9% | 55.2% | 49.1% | 43.0% | 38.6% |

| Second face at a pentagon edge | 5 | 6 | 7 | 8 | 9 | ≥ 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Edges that pass | 71.6% | 65.0% | 63.0% | 60.7% | 59.3% | 59.3% |

Short faces matter most. Parity matters little: 66.2% of pentagon edges pass
beside an odd face and 63.5% beside an even one. When both faces have length
at least six, equal parity gives 53.7% and different parity 52.2%. Each map
contributes one existing coloring, so these rates are not a uniform sample of
all colorings.

### Which structural properties are useful

| Property | Use in S10 |
| --- | --- |
| Length of the shorter face | Decisive. It separates mergers that always lift from the others. |
| 2-edge cuts | Required for safety: the two faces must share exactly one edge. |
| 3-edge cuts | Not needed. The proofs of §2–§4 never exclude them. |
| Parity | Kept, to stay in the even-wave framework. Dropping it changed the number of hard deletions by less than 1%. |
| Four pentagons around an edge | Selects the diamond, whose inverse is proven. |
| Lengths of the two side faces | Tie-break. Each loses one side, so short ones soon become easy faces. |
| Position relative to the active face | Rejected. Staying next to it cost 12% more hard deletions. |

The last three rows come from variants of the rule on `waterworld-3` and four
random maps with 1500 faces. All variants recolored all five maps:

| Variant | Hard deletions | Diamonds | Rotations |
| --- | ---: | ---: | ---: |
| S10 | 1278 | 336 | 334 |
| No diamond priority | 1252 | 177 | 352 |
| Any parity | 1273 | 335 | 357 |
| Stay next to the active face | 1431 | 344 | 323 |
| Smallest neighbor first | 1529 | 275 | 377 |
| First admissible edge | 2296 | 6 | 644 |
| Largest side faces first | 4320 | 252 | 930 |

## 2. Mergers that can always be undone

The graphs are plane, cubic, connected, loopless and bridgeless. Parallel
edges are allowed. An edge is *safe* when it lies in no 2-edge cut, that is,
when its two faces share no other edge. Deleting a safe edge and suppressing
its ends stays in the class.

**Lemma 1.** If the deleted edge lies on a face of length 2, 3 or 4, every
coloring of the smaller graph extends to the larger one with at most one
switch of a whole two-colored cycle.

*Proof.* *Digon.* Both ends lie on the same replacement edge, so they share
a two-colored cycle.

*Triangle $uvw$, with $uv$ deleted.* Both replacement edges end at $w$. They
have distinct colors $x,y$ and lie on the $xy$ cycle through $w$.

*Quadrilateral $uvwz$, with $uv$ deleted.* The replacement edges end at $z$
and $w$, joined by an edge of color $t\ne x,y$. If $x=y$, the edge $zw$ puts
both on one $xt$ cycle. If $x\ne y$ and they share an $xy$ cycle, the direct
inverse applies. Otherwise switch the whole $xy$ cycle through the first one.
Its color becomes $y$, $zw$ still has color $t$, and the case $x=y$ applies.
$\square$

A safe side always exists on these faces. Two consecutive sides cannot form a
2-edge cut, since the third edge at their common vertex would be a bridge. In
a quadrilateral, by planarity, at most one pair of opposite sides can.

## 3. The S10 rule

1. While a face of length below five exists, take a shortest one and delete
   one of its safe sides. On a quadrilateral choose the pair of side faces
   containing the shortest face, then the smallest sum of their lengths, then
   the longest neighbor.
2. Otherwise make one *even pentagon step* on a pentagon $P$, starting a new
   wave:
   - **(a)** merge $P$ with an odd neighbor $N$ across a safe edge. The
     result has even length $|N|+1$;
   - **(b)** or take an even neighbor $N$ and a hexagon $H$ meeting $P$ and
     $N$ at one vertex, where each two of the three faces share exactly one
     edge. Delete $P|N$. The hexagon becomes a pentagon and shares one edge
     with the merged face. Merge them. The result has length $|N|+2$.

   Prefer the center of a diamond, then the smallest sum of the lengths of
   the two side faces, then the longest $N$.

Remaining ties follow the order in which the vertices appear in the input.
The rule reads only face lengths and incidences, never a coloring. A merger on
a short face can change the parity of the active face. S10 then closes that
wave, and the next pentagon step starts another. Waves are therefore shorter
than in S9: this is the price of the new order.

**Theorem 2.** If every face has length at least five, step (a) or (b)
exists. Hence S10 always reaches Theta.

*Proof.* *A region without 2-edge cuts.* If the graph has no 2-edge cut, let
$S$ be the whole graph. Otherwise let $S$ be a side, with the fewest vertices,
among all sides of 2-edge cuts, and let $\{e,f\}$ be its cut. No edge $h$ of
$S$ lies in a 2-edge cut $\{h,k\}$ of the graph:

- if $S-h$ is disconnected, each part contains an end of $e$ or $f$, since $h$
  is not a bridge. Then $\{h,e\}$ is a cut with a side properly inside $S$;
- if $S-h$ is connected and $k\notin S$, every component left on the other
  side is still attached to $S-h$, since $k$ is not a bridge. The graph stays
  connected;
- if $S-h$ is connected and $k\in S$, the other side stays connected, so one
  side of $\{h,k\}$ lies properly inside $S$.

The first and third cases contradict the choice of $S$, the second the cut.
Close $S$ with an edge joining its two attachment vertices. This gives a plane
cubic graph $S^+$ with no 2-edge cut. It is not Theta, since the original
graph has no digon. The two faces beside the closing edge are *special* and
have length at least 3. The others are faces of the original graph, of length
at least 5. Two faces share at most one edge of $S$.

*Discharging.* Suppose no step exists, and let $P$ be a non-special pentagon.
All its sides are safe, so all its neighbors are even in the original graph,
or (a) applies. If a non-special neighbor were a hexagon $H$, the next
neighbor $N$ around $P$ would meet both at a vertex, and (b) would apply. So
the non-special neighbors of $P$ are even with length at least 8. In
particular, no two non-special pentagons are adjacent, and among the
consecutive neighbors of any face no two are such pentagons.

Give each face $F$ of $S^+$ the charge $6-|F|$. By Euler's formula the total
is 12. Each non-special pentagon sends $1/5$ across each side and ends with 0.
Hexagons receive nothing and keep 0. Odd faces of length at least 7 receive
nothing and stay negative. An even face of length $L\ge 8$ receives at most
$L/10$ and ends with at most $6-0.9L<0$. A special face of length $a\ge 3$
receives at most $a/10$ and ends with at most $6-0.9a\le 3.3$. The final total
is at most $6.6<12$, a contradiction.

*Conclusion.* Every step deletes safe edges and removes vertices, so the
reduction ends at Theta. $\square$

So $\{F_2,F_3,F_4,(5,\text{odd}),(5,6,\text{even})\}$ is an unavoidable set
that also supplies an even merger. It refines Wernicke's set, in which a
pentagon meets a pentagon or a hexagon.

## 4. Undoing a pentagon step

If the direct inverse applies, S10 uses it. Otherwise it removes all five
sides of the pentagon. By parity the five outgoing edges have colors
$a,a,a,b,c$.

**Lemma 3.** This coloring extends to the pentagon if and only if the two
single colors $b,c$ are on adjacent edges. *(Finite check on 60 words.)*

**Diamond.** Suppose the two pentagons at the deleted edge have pentagons at
both ends, forming a disc with six outgoing edges. Of the 183 colorings of
these six edges that parity allows, 96 extend inside. From each of the others,
switches of two-colored chains *outside* the disc reach one of the 96 in at
most five rounds, for every planar arrangement of the chains. This is
Birkhoff's reducible configuration. `diamond_levels()` repeats the finite
computation, and the inverse follows its table.

**Rotation.** Let $b,c$ be on non-adjacent edges $i,j$. The $ab$ chain from
$i$ ends at another outgoing edge. Switching it moves the single color there.
If it lands next to $j$, Lemma 3 applies, and the same holds for $j$.
Otherwise S10 alternately moves the single color that stayed still in the
previous step.

**Theorem 4.** The rotation either reaches a coloring that extends, or
returns exactly to its first coloring.

*Proof.* Take as state the coloring together with the single color that moved
last. Switching the chain of that color again recovers the previous state, so
the step is injective on a finite set. If the rotation never exits, the first
repeated state must be the initial one. $\square$

**Inner switch.** After a closed rotation, S10 visits its colorings in order.
For each one it switches, one at a time, the two-colored cycles that do not
reach the pentagon, and tries a new rotation. This applies
[§6 of the pentagon study](reconstruction_from_even_waves-v4.md), where such a
switch can lead to another orbit or break a required chain. If every trial
closes, S10 restores the coloring and reports `closed_kempe_rotation`.

Both halves of S10 are needed. On `waterworld-3`, S9's selection with S10's
inverse restores 844 of 2 732 moves, and S10's selection with S9's inverse
52 of 2 787. Together they restore all 2 787.

## 5. A certificate read from the graph

**Corollary 5.** If the S10 trace of a map contains no open pentagon step,
every coloring of Theta lifts to the whole map.

This follows from Lemma 1 and the diamond, and is decided before any color is
assigned. It covers 40 of 40 random `-r2` maps with 60 faces and 40 of 40 with
300. For `-r1` maps it covers 36 of 40 with 30 faces, 19 of 40 with 60 and none
of 40 with 150. On maps with all faces of length at least five it holds
for 6559 of 7290 with 24 faces. None of the large maps tested has it, and S10
then depends on the rotation. The condition is sufficient, not necessary.

## 6. S9 and S10 on the same maps

Both strategies start from the same embedding. "Hard" is the mean number of
hard deletions.

| Maps | S9 complete | S10 complete | S9 hard | S10 hard |
| --- | ---: | ---: | ---: | ---: |
| 40 `-r1`, 30 faces | 5 | **40** | 6.5 | 0.1 |
| 40 `-r1`, 60 faces | 0 | **40** | 15.9 | 2.3 |
| 40 `-r1`, 150 faces | 0 | **40** | 42.9 | 13.2 |
| 20 `-r1`, 400 faces | 0 | **20** | 120.0 | 50.1 |
| 40 `-r2`, 60 faces | 0 | **40** | 8.0 | 0 |
| 20 `-r2`, 300 faces | 0 | **20** | 47.8 | 0 |
| 10 `waterworld` maps, 17–9249 faces | 0 | **10** | 1 629 | 794 |
| 3 reference maps, about 8000 faces | 0 | **3** | 2 236 | 1 237 |

The two halves can be exchanged. Complete maps:

| Maps | S9 choice, S9 inverse | S9 choice, S10 inverse | S10 choice, S9 inverse | S10 choice, S10 inverse |
| --- | ---: | ---: | ---: | ---: |
| `-r1`, 30 faces | 5/40 | 7/40 | 38/40 | 40/40 |
| `-r1`, 60 faces | 0/40 | 0/40 | 18/40 | 40/40 |
| `-r1`, 150 faces | 0/40 | 0/40 | 1/40 | 40/40 |
| `-r1`, 400 faces | 0/20 | 0/20 | 0/20 | 20/20 |
| `-r2`, 60 faces | 0/40 | 3/40 | 40/40 | 40/40 |
| `-r2`, 300 faces | 0/20 | 0/20 | 20/20 | 20/20 |

The choice of edges alone solves small maps. Large ones also need the new
inverse.

For the large maps, the table gives the inverse moves restored and the total.
Times cover reduction and coloring, with several runs in parallel.

| Map | Faces | S9 restored | S10 restored | S9 hard | S10 hard | S9 / S10 seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `waterworld-1` | 5 696 | 47 / 5 539 | **5 693 / 5 693** | 1 254 | 274 | 69 / 82 |
| `waterworld-2` | 6 635 | 10 / 6 476 | **6 632 / 6 632** | 1 440 | 311 | 103 / 115 |
| `waterworld-3` | 2 790 | 170 / 2 732 | **2 787 / 2 787** | 769 | 383 | 16 / 18 |
| `waterworld-4` | 9 249 | 843 / 9 093 | **9 246 / 9 246** | 2 554 | 1 450 | 302 / 303 |
| `waterworld-5` | 7 860 | 377 / 7 714 | **7 857 / 7 857** | 2 115 | 1 182 | 212 / 247 |
| `waterworld-6` | 8 750 | 1 107 / 8 592 | **8 747 / 8 747** | 2 375 | 1 321 | 267 / 287 |
| `waterworld-7` | 7 793 | 134 / 7 656 | **7 790 / 7 790** | 2 116 | 1 216 | 150 / 159 |
| `waterworld-8` | 17 | 2 / 13 | **14 / 14** | 2 | 1 | 0 / 0 |
| `waterworld-9` | 5 265 | 48 / 5 165 | **5 262 / 5 262** | 1 393 | 604 | 58 / 69 |
| `waterworld-10` | 8 176 | 417 / 8 031 | **8 173 / 8 173** | 2 273 | 1 201 | 234 / 270 |
| Reference map 0 | 8 034 | 308 / 7 899 | **8 031 / 8 031** | 2 219 | 1 226 | 228 / 264 |
| Reference map 50 | 8 030 | 2 / 7 883 | **8 027 / 8 027** | 2 248 | 1 239 | 227 / 264 |
| Reference map 100 | 8 039 | 126 / 7 893 | **8 036 / 8 036** | 2 241 | 1 246 | 230 / 265 |

**Exhaustive check.** S10 recolored all 456 967 maps with 12 to 27 faces whose
faces all have length at least five and whose dual is 3-connected. Each map was
entered once, in the order given by plantri. The longest rotation took 16
steps, and none closed.

**Reference maps.** S10 recolored all 151 colored reference maps, of about 8000 faces
each: 1 213 413 moves, 184 518 pentagon steps, and a longest rotation of 20
steps. No rotation closed. S9 ran on three of them only, because each run takes
about four minutes and 1 GB of memory. The existing colorings of these maps
were used in §1 but never by S10.

## 7. Where S10 can still stop

The final version has not stopped on any map or input order tested. The
closest cases show what a failure would look like.

**Closed rotations are real.** The map in
[`s10-inner-switch-27.planar`](../../ct/examples/planar/s10-inner-switch-27.planar)
has 27 faces: 16 pentagons, 8 hexagons, 2 heptagons and 1 octagon. With
the rotation alone, S10 stopped on it for 6–7% of the input orders. The
common features were:

- the block was at the last inverse move, a (5,7) deletion on the full map;
- the two side faces were pentagons, but the second central face was a
  heptagon, so the diamond rule did not apply;
- the outcome depended on the input order, because ties change the coloring
  that arrives at that step, not only the choice of the edge.

The inner switch solved every one of these cases.

**The first coloring may not be enough.** One map with 26 faces was found by
disabling the diamond priority. In 20 of 6000 input orders its rotation closed
after 20 steps and the first coloring was not enough: it had a single inner
cycle, and its switch led to another closed rotation. The 20 colorings together offered 46 inner
switches, and 38 of them worked. This is why S10 searches the whole orbit.

**Nontrivial 5-edge cuts are not required.** The 26-face and 27-face maps have
no cyclic 5-edge cut with more than one face on both sides. The
[earlier finite search](reconstruction_from_even_waves-v4.md) found no closed
rotation without such a cut up to 22 faces. That does not extend to 26.

**Search for a failure.** None of these runs was blocked:

| Search | Runs | Inner switches used |
| --- | ---: | ---: |
| All maps with 20–27 faces and no face below five, in 3 to 11 input orders each | 1 788 142 | 0 |
| The 3485 such maps with 20–25 faces and an open step, 40 perturbed colorings each | 139 400 | 0 |
| The 27-face map, shuffled input orders | 6001 | 394 |
| The 27-face map, perturbed colorings | 12 000 | 1300 |
| All such maps with 20–24 faces, no diamond priority, 7 orders each | 71 932 | 1 |
| The 26-face map, no diamond priority, shuffled orders | 6001 | 24 |
| Single pentagons in 2 to 8 nested rings of five faces (one-off script) | 115 200 | 417 |

The first row shows that closed rotations are rare. The third shows that they
can still be frequent on a particular map, so a random sample may miss them.

**What a failure needs.** An open pentagon step whose rotation closes, and
whose orbit contains no inner cycle leading out. It would not contradict the
Four Color Theorem: the map would have a coloring that S10 does not reach from
the one it carries. An earlier version of this note conjectured that every
closed rotation has an inner switch that leaves it. This is false.

**Proposition 6.** There is a map with 87 faces, all of length at least five,
with a pentagon $P$ and a coloring of the edges that are not sides of $P$, from
which no sequence of switches, of any length, leads to a coloring that extends
to $P$.

*Proof.* A finite check. The map and the coloring come from a preprint of
December 2026 by [Righi](https://doi.org/10.5281/zenodo.25365237). From that
coloring, all possible switches together reach 20 colorings, up to the names of
the colors. In none of them are the two single colors on adjacent edges, so by
Lemma 3 none extends. $\square$

The preprint has not been refereed. The map is in
[`s10-blocked-pentagon-87.planar`](../../ct/examples/planar/s10-blocked-pentagon-87.planar),
where $P$ is the first face. The tests in
[`test_selection10.py`](../../ct/tests/test_selection10.py) repeat the check and
confirm the facts below, with the finite checks of Corollary 8. The map has 44
pentagons, and its longest faces have length ten. Its dual is internally
6-connected, so no short cut explains the block. The 20 colorings have the
structure that the [pentagon study](reconstruction_from_even_waves-v4.md)
derives for the smallest possible case:

- each of the five non-adjacent pairs of edges carries the single colors in four
  colorings;
- one rotation goes through all 20 and closes;
- every second coloring has exactly one inner cycle, and the others have none.
  Its switch only jumps ten steps along the same rotation.

Called on this pentagon with this coloring, `insert_on_pentagon()` finds no way
out. S10 still recolors the map from Theta, and this is certain in advance: the
four pentagon steps of its trace are all at the center of a diamond
(Corollary 5).

**Excluding diamonds is not enough.** The block survives when the rest of the
map grows.

**Lemma 7.** Replace a vertex that is not on $P$ by a plane cubic map from which
one vertex has been removed. If no sequence of switches leads from a coloring to
one that extends to $P$, the same holds in the new map for every coloring that
agrees with it outside the new piece.

*Proof.* By parity the three edges that enter the piece have different colors,
as they had at the old vertex. A two-colored chain that enters the piece
therefore leaves it by the only other entering edge with one of its two colors,
as it did at the vertex. Contracting the piece turns every coloring into one of
the old map, and every switch into a switch or into no change. $\square$

**Corollary 8.** There is a map without diamonds, with all faces of length at
least five, whose first S10 step cannot be undone, by any sequence of switches,
from some colorings of the smaller map.

*Proof.* Start from the map of Proposition 6. The neighbors of $P$ have lengths
5, 9, 6, 9, 7 in cyclic order. Call the first three $A$, $N$ and $B$. The
neighbors of $A$ have lengths 5, 7, 5, 6, 9 in cyclic order. The first is $P$ and
the last is $N$. Call $C$ the one of length 6. Every pentagon other than $P$ and
$A$, and also $C$, has a vertex that lies on none of $P,A,N,B$ (finite check).
Replace each of these vertices by a truncated icosahedron without one vertex.

The replaced vertices lie on none of $P,A,N,B$, which keep their lengths. Every
other face gains at least three sides at each replaced vertex it meets, so the
other old pentagons now have length at least 8, and $C$ at least 9. The new
pentagons meet only faces of length at least 6. The only adjacent pentagons are
$P$ and $A$, so there is no diamond. The two side faces have total length 11 at
the edge between $P$ and $N$, at least 13 at the other sides of $P$ and $A$, and
at least 12 at the sides of the new pentagons. Since $N$ has odd length, S10
deletes the edge between $P$ and $N$ first, by rule 2(a).

For each side of $P$, 12 of the 20 colorings come from a coloring of the map
without that side. They extend to the new pieces, because the truncated
icosahedron has a Tait coloring. By Lemma 7 no sequence of switches outside $P$
helps. A switch in the smaller map acts outside $P$ as several of these switches,
so it does not help either. $\square$

**What is still open.** Whether S10 ever arrives at an open step with such a
coloring. Theta has only one coloring, up to the names of the colors, and every
choice of S10 is deterministic, so exactly one coloring arrives at each step. In
the searches above it was never a blocked one. A proof that S10 always succeeds
must control that coloring, because the step alone does not decide.

**A possible next step** is to add more reducible configurations with a proven
inverse, which removes open steps. A preliminary computation indicates that
the diamond with one central hexagon is also reducible in the same sense (all
546 boundary colorings, six rounds). A diamond with one tip hexagon is not
(312 of 546), nor are three pentagons at a vertex (102 of 183).
[S11](certified_even_waves-v1.md) takes this step with a catalogue of 374
configurations.

## 8. Relation to known work

S10 does not contain a new proof of the Four Color Theorem. Removing faces of
length at most five in order and recoloring with chains is Kempe's method of
1879. Heawood showed in 1890 that its pentagon case is incomplete. Repeating
Kempe switches around an uncolored region was studied by Kittell in 1935. By
Proposition 6 no number of switches is always enough. The diamond is Birkhoff's.
What is specific here is the combination with even waves (Theorem 2), the exact
detection of a closed rotation, the ordered search along its orbit, and the
measurements.

- [The four colour theorem, MacTutor](https://mathshistory.st-andrews.ac.uk/HistTopics/The_four_colour_theorem/):
  Kempe, Heawood, Birkhoff, Heesch.
- [R. Wilson, Wolfgang Haken and the four-color problem](https://celebratio.org/Haken_W/article/793):
  Wernicke, Franklin, unavoidable sets.
- [A new way to prove configuration reducibility using gauge theory](https://arxiv.org/abs/2412.18558):
  the Birkhoff diamond and the 31 colorings of its ring, which are the
  183 words above up to renaming the colors.
- [Errera graph](https://mathworld.wolfram.com/ErreraGraph.html): a map on
  which Kempe's method can fail, with 17 vertices and 45 edges.
- [E. Gethner et al., How false is Kempe's proof of the Four Color Theorem? Part II](https://msp.org/involve/2009/2-3/p01.xhtml):
  Kempe–Kittell switches on such maps.
- [M. A. Righi, A planar triangulation in which Kempe changes cannot always free a vertex of degree five](https://doi.org/10.5281/zenodo.25365237),
  preprint, December 2026, with
  [data and programs](https://github.com/righi/kempe-degree-five): the map and
  the coloring of Proposition 6. Its other results were not checked here.

## 9. Reproducing the results

From `ct/`, with `PY=../.venv/bin/python` and
`STUDY=experiments/reducible_first_study.py`:

```bash
$PY 4ct.py -s10 -p examples/planar/waterworld-3.planar -o debug/waterworld-s10
$PY 4ct.py -s10 -p examples/planar/s10-blocked-pentagon-87.planar -o debug/blocked-s10
$PY -m pytest tests/test_selection10.py -q
$PY $STUDY compare r1:30:1-40 r1:60:1-40 r1:150:1-40 r1:400:1-20 r2:60:1-40 r2:300:1-20 --cross
$PY $STUDY variants examples/planar/waterworld-3.planar r1:1500:1-4
$PY $STUDY descent maps_3000_maps_of_8000_faces.colored.planar:0-39
$PY $STUDY s10 maps_3000_maps_of_8000_faces.colored.planar:0-150
$PY $STUDY exhaustive 24 25 26 27 --plantri PATH_TO_PLANTRI
$PY $STUDY exhaustive 24 --shuffle 10 --plantri PATH_TO_PLANTRI
$PY $STUDY exhaustive 24 --perturb 40 --plantri PATH_TO_PLANTRI
$PY $STUDY predictor 13 --plantri-options "-m3 -c3" --plantri PATH_TO_PLANTRI
```

The study uses a faster reduction. A test checks that it repeats the edge IDs,
the trace and the final coloring of the production module.
