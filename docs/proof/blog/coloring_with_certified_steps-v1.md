# Take the map apart, then rebuild it in color

*How the S11 algorithm colors maps, when it can guarantee the result in
advance, and what is still missing for a proof.*

![A map with 192 faces on a sphere, with its edges in three colors and its faces in four colors](figures/hero.svg)

Four colors are enough for every map. Appel and Haken proved it in 1976, with
a long computer check. This project asks a more hands-on question: is there a
simple procedure that takes any map apart, piece by piece, and colors it while
putting it back together?

S11 is the latest version of that procedure. In brief:

- It reduces any map to the smallest one, with three faces, and then rebuilds
  it in reverse order, coloring as it goes.
- Before it assigns the first color, it can often **certify** that the rebuild
  will succeed.
- It certified every map of the test sets, from 12 to 9,249 faces.
- It is **not** a new proof of the Four Color Theorem. There is a map with 192
  faces, the one above, where one step has no guarantee. S11 still colors it,
  but nobody has proven that this always happens.

## Color the edges instead of the faces

S11 works on maps where exactly three faces meet at every corner. This is the
hard case, and every other map can be brought back to it. In 1880 Peter Tait
noticed that coloring the *faces* of such a map with four colors is the same
problem as coloring its *edges* with three, so that the three edges at each
corner are all different.

![A dodecahedron with its faces in four colors, and the same map with its edges in three colors](figures/faces-and-edges.svg)

Each edge color tells how the face color changes when you cross that edge.
Given the edges, you pick a color for one face and walk from face to face. All
the algorithms of this project color the edges.

## Taking the map apart

Delete one edge. The two faces beside it merge into one, and the two corners at
its ends disappear, because only two edges are left there and they join into a
single edge. Faces with *a* and *b* sides become one face with
*a* + *b* − 4 sides. The rest of the map does not change, except that the two
faces at the ends of the edge lose one side each.

Every deletion removes one face. Repeat it, and the map shrinks to **Theta**:
two corners joined by three edges, with three faces. Coloring Theta is
immediate, one color per edge. Here is the whole journey for the dodecahedron,
as S11 does it.

![Ten steps from the dodecahedron with 12 faces to Theta with 3 faces](figures/unwinding.svg)

One rule must hold all the way: a deletion must never leave a *bridge*, an edge
with the same face on both sides. A map with a bridge has no such coloring.

## Putting an edge back

Now go back. An edge returns, and its two ends land in the middle of two
colored edges. How do we color it?

Follow two colors, say orange and blue. Every corner has exactly one edge of
each, so the orange and blue edges form closed cycles, and the two colors
alternate along each cycle. Everything depends on where the two ends land.

![Left: both ends land on one two-colored cycle, which can be recolored. Right: they land on two different cycles, and the edge is blocked](figures/returning-an-edge.svg)

If they land on the **same** cycle, the cycle grows by two edges. Its length
stays even, the two colors alternate again, and the new edge takes the third
color. If they land on **two different** cycles, both become odd and the edge
is blocked for that pair of colors.

A blocked edge is not the end. You can first exchange two colors along a chain
elsewhere and try again. This is the switch that Alfred Kempe introduced in
1879. For an edge on a face with two, three or four sides, switches always
solve the problem, and this is proven. The pentagon is where Kempe's own proof
failed, and it cannot be avoided: a map with no face below five sides has at
least twelve pentagons.

## Repair a region, not a single edge

S11 changes the question. When an edge returns next to a pentagon, it does not
try to rescue the colors around it. It erases the colors of a whole group of
faces and colors the group again.

The group must be chosen well. The oldest good one is the **Birkhoff diamond**,
four pentagons around one edge, with six edges leaving it. Such a group is
called a *configuration*, and the number of outgoing edges is its *ring size*.

![The Birkhoff diamond with its six outgoing edges, and a chart of the 183 colorings of those edges by level](figures/diamond-levels.svg)

After the diamond is emptied, the rest of the map still colors the six outgoing
edges. Every coloring obeys a parity rule, which leaves 183 ways to do it:

- 96 extend at once to the inside of the diamond. Call them **level 0**.
- The other 87 are blocked, but some switch *outside* the diamond leads to a
  lower level. The levels go up to 5.

At first sight the second claim is impossible, because we do not know what the
rest of the map looks like. What saves us is that the map is flat.

![A blocked coloring at level 2. Its two chains can run in two ways, and in both ways one switch leads to a lower level](figures/outside-switches.svg)

Leave the diamond along an orange or blue edge and follow the two colors. The
chain must come back through another outgoing edge. Two such chains cannot
cross, so the four ends in the picture can be paired in only two ways. A
computer checks both, and finds a good switch in each. We do not need to know
the map. We only need to look at which case occurs.

A configuration where every coloring has a level is called **D-reducible**.
The idea goes back to Heinrich Heesch. Checking one is a finite computation,
and the conclusion holds for every map that contains the configuration.

## One step back, in full

This is a real step, the last one of the dodecahedron's return. The map with 11
faces is colored, and the first deleted edge must come back.

![Four stages: the smaller map in color, the diamond emptied, a switch on a chain of three edges, the diamond colored again](figures/one-step-back.svg)

1. The smaller map has some coloring. Any coloring will do.
2. The edge returns inside a diamond of four pentagons, and the diamond loses
   its colors. Its six outgoing edges carry the blocked coloring of the
   previous picture, at level 2.
3. The orange and blue chains of that picture would always work. S11 looks at
   the real chains of all color pairs and finds something better: exchanging
   green and blue on a chain of three edges leads straight to level 0.
4. The inside is colored again, and the dodecahedron is done.

## A catalogue of 374 configurations

The diamond alone is not enough, since many maps do not contain it. S11 uses a
catalogue of 374 D-reducible configurations, with ring sizes from 6 to 11.

![Six example configurations and the number of configurations for each ring size: 1, 1, 5, 15, 70 and 282](figures/catalogue.svg)

The catalogue was not collected by looking at the test maps. It comes from a
rule: start with one pentagon, add faces one at a time while the ring stays
within a limit, and stop as soon as the group is D-reducible and contains a
suitable edge to delete. A configuration also counts when it appears in the map
as its mirror image.

## The rule of S11

Everything is now in place. At each step S11 asks two questions.

![Decision chart. A face below five sides is merged. Otherwise a pentagon step is taken inside a configuration, or anywhere if no configuration occurs](figures/the-rule.svg)

If several configurations occur, the smallest ring wins. The remaining ties are
settled by the sizes of the nearby faces and finally by the order of the input,
so the same input always gives the same result.

The pentagon steps have one more property, inherited from the earlier
strategies of the project: they always produce a face with an **even** number
of sides.

![Two even pentagon steps. A pentagon and a heptagon merge into an octagon. A pentagon, a hexagon and another hexagon merge into an octagon with two deletions](figures/even-steps.svg)

With an odd neighbor, one deletion is enough. With an even neighbor, a second
deletion takes in a hexagon that touches both faces at the same corner. When
every face has at least five sides, one of these two moves always exists
somewhere on the map. This is proven, so S11 never runs out of moves on the way
to Theta.

The guarantee itself does not depend on this parity. It comes only from the
configuration.

## A guarantee before the first color

Put the pieces together:

> **If every pentagon step of the way down was taken inside a configuration of
> the catalogue, the way back always succeeds, from any coloring of Theta.**

The program knows this as soon as it reaches Theta, before it colors anything.
On a map with 27 faces that needed special care in the previous version, S10,
the log now says:

```text
S11 step 1: SELECT-S11-RING-7 edge (29, 30) (case: 5, 5 -> 6, configuration: 5-5-5-6, faces left: 26)
...
S11 certificate: every step has a proven inverse, so the reconstruction cannot stop
```

How often does it happen? In these tests, always.

| Maps | Certified | Largest ring used |
| --- | ---: | ---: |
| All 35,702 maps with 12 to 25 faces, no face below five sides, 3-connected | 35,702 | 8 |
| 96 random maps with 150, 500 and 1,500 faces | 96 | 9 |
| 25 random maps of another kind, 150 and 500 faces | 25 | none needed |
| 10 "waterworld" maps with 17 to 9,249 faces | 10 | 9 |
| 2 reference maps with about 8,000 faces | 2 | 9 |
| 15 maps with twelve isolated pentagons among hexagons, 12 to 642 faces | 15 | 11 |
| 280 variants of those maps with random changes | 280 | 10 |

All of them were then colored, and every coloring was checked. The longest
repair took five rounds of switches.

S11 is not built for speed. It rebuilds its data after every deletion, so the
time grows with the square of the size: about six seconds for 1,500 faces, and
a few minutes for 9,000.

## What is proven, and what is not

![The way down to Theta is proven. The way back is proven for small faces and for the 374 configurations, and not proven for open pentagon steps](figures/proven-and-open.svg)

When no configuration occurs, S11 still deletes an edge, but it marks the step
as **open**. On the way back an open step uses the method of S10, based on
rotating the colors around the pentagon. That method has succeeded in every test,
without a proof that it must.

| Statement | Status |
| --- | --- |
| S11 takes every bridgeless map down to Theta | Proven |
| Steps on faces with two, three or four sides can be undone | Proven |
| Steps inside one of the 374 configurations can be undone | Proven, with a finite computation |
| A map without open steps is always colored | Proven |
| No map of the test sets has an open step | Observed |
| No map at all has an open step | **False**: see the 192-face map |
| An open step can always be undone | **Open** |
| Some larger catalogue covers every map, with steps that S11 can use | **Open** |

### The map that escapes

If every map contained at least one of the 374 configurations, the Four Color
Theorem would follow. It is not so.

![Left: a map with 92 faces that contains a configuration of ring size 11. Right: the map with 192 faces, where none of the 374 configurations occurs](figures/covered-and-uncovered.svg)

On the left, twelve pentagons are lost among 80 hexagons. No configuration up to
ring size 10 occurs there, but one of ring size 11 does. On the right, 72
pentagons, 60 hexagons and 60 heptagons are arranged with the symmetry of the
icosahedron, and nothing in the catalogue fits, in either orientation. The
check is finite and easy to repeat.

S11 still colors this map. Only the first of its 189 steps is open: after it,
the symmetry is broken and every pentagon step finds a configuration. A
D-reducible configuration of ring size 12 would cover the first step too. The
map came from a random search, so there may be smaller examples.

Some map had to escape. Edward F. Moore built maps that resist this kind of
approach, and one of them contains no reducible configuration with ring size 11
or less [1]. No catalogue that stops at 11 can cover everything.

### Two ways to finish

**Prove that an open step can always be undone.** After an open step, the
rotation of colors around the pentagon either frees the edge or returns exactly
to where it started. In the second case S10 goes through the colorings of
the rotation and tries one extra switch, on a cycle that does not reach the
pentagon. In every case met so far, one such switch was enough. Whether this is
always true is the open question, and it concerns colorings.

**Prove that a larger catalogue covers every map.** This question concerns only
the shape of maps, and most of the work exists. John Steinberger found 2,822
D-reducible configurations, with ring sizes up to 16, such that every
*internally 6-connected* map contains at least one [2]. These are the maps
without short separating cycles. Two pieces are missing before S11 could use
his set:

- a treatment of the other maps, which would have to be cut in two, colored
  separately and glued;
- an even step inside each configuration, or a version of S11 that accepts odd
  steps.

Either result would turn S11 into a complete algorithm. The first would also
give a new proof of the theorem. The second would follow the classical one.

## Where S11 stands

The ingredients are classical: Tait's edges, Kempe's switches, Birkhoff's
diamond, Heesch's reducibility. Recent work goes much further in the same
direction. A 2026 paper by Inoue and others uses more than 8,200 D-reducible
configurations to color any planar map in time close to linear [3].

What S11 adds is modest and concrete. It is a short deterministic rule, it
reports for each map whether its own success is guaranteed, and it points at the
exact step where the guarantee stops.

## Try it

The code is in the
[maps-coloring-python](https://github.com/stefanutti/maps-coloring-python)
repository. From the `ct` folder:

```bash
uv run --python ../.venv/bin/python python 4ct.py -s11 -p examples/planar/s10-inner-switch-27.planar -o debug/s11
```

```bash
uv run --python ../.venv/bin/python python 4ct.py -s11 -p examples/planar/s11-open-step-192.planar -o debug/s11-open
```

The first map is certified. The second is the map that escapes, and the program
warns about its first step.

The proofs, the full measurements and the commands to repeat them are in
[Even waves inside reducible configurations](../certified_even_waves-v1.md). The
rotation, the inner switch and the existence of the even step are in
[Reducible-first even waves](../reducible_first_even_waves-v1.md).

## References

1. R. Wilson, [Wolfgang Haken and the four-color problem](https://celebratio.org/Haken_W/article/793).
2. J. P. Steinberger, [An unavoidable set of D-reducible configurations](https://arxiv.org/abs/0905.0043).
3. Y. Inoue et al., [The Four Color Theorem with Linearly Many Reducible Configurations and Near-Linear Time Coloring](https://arxiv.org/abs/2603.24880).
