# Even waves inside reducible configurations: the S11 strategy, v1

[S10](reducible_first_even_waves-v1.md) can stop only at an *open pentagon
step*, whose Kempe rotation may close on itself. S11 avoids these steps by
choosing the deleted edges differently: it deletes a pentagon side inside a
configuration that is known to be D-reducible, and it recolors the whole
configuration when the edge returns. S9 and S10 are unchanged.

| Claim | Status |
| --- | --- |
| A step inside a D-reducible configuration can be undone for every coloring | Proven, §1 |
| The 374 configurations of the catalogue are D-reducible | Proven with a finite computation, §3 |
| S11 always reaches Theta | Proven: without a configuration it takes the S10 step, §2 |
| A map whose S11 trace has no open step is always recolored | Proven, §4 |
| Every map of the test sets had a trace without open steps | Observed, §5 |
| Every map has such a trace | **False** with this catalogue: a map with 192 faces has an open step, §6 |
| An open step can always be undone | **Open.** The conjecture of [S10](reducible_first_even_waves-v1.md) that would have proven it is false, §6 |

## 1. Why a reducible configuration gives a guarantee

A *configuration* is a set of faces with given lengths and incidences whose
union is a disc. The edges that end on the disc from outside are its outgoing
edges, and their number is the *ring size*. A *word* is a coloring of the
outgoing edges in which the numbers of edges of each color have the same
parity. Every Tait coloring outside the disc gives a word, because each
two-colored chain that leaves the disc must return to it.

Give level 0 to the words that extend to a coloring of all edges on the faces
of the configuration. Give level $k$ to a word that has no lower level and has
a color $c$ with this property: for *every* planar pairing of the outgoing
edges not colored $c$, switching some of the paired chains produces a word of
level below $k$. The configuration is **D-reducible** when every word has a
level.

**Theorem 1.** Let $K$ be a D-reducible configuration in a plane cubic graph
$G$, and let $G'$ be the graph obtained by deleting inner edges of $K$ and
suppressing their ends. Every Tait coloring of $G'$ can be transformed into one of $G$
with Kempe switches outside $K$ followed by a new coloring of $K$.

*Proof.* An end of a deleted edge lies on two faces of $K$, so all its three
edges lie on faces of $K$. The edges of $G$ that are on no face of $K$ are
therefore edges of $G'$ too, and they keep their colors. They color all of
$G$ outside $K$ and define a word $w$. If $w$ has level $k>0$, take its color
$c$. The chains in the other two colors that start at the outgoing edges are
disjoint paths outside an open disc of the sphere, so they pair the outgoing
edges without crossings. By definition some switch leads to a level below $k$.
After at most $k$ rounds the word has level 0 and extends to $K$. $\square$

The theorem holds for every coloring of $G'$. The rotation and the inner
switch of S10 are not needed.

## 2. The S11 rule

1. While a face of length below five exists, S11 takes the S10 step. Its
   inverse is proven by [Lemma 1 of S10](reducible_first_even_waves-v1.md).
2. Otherwise it looks for a configuration of the catalogue that contains an
   *even pentagon step*. This is the S10 step: a pentagon merged with an odd
   neighbor, or with an even neighbor and then with a hexagon that meets both
   at one vertex. All two or three faces of the step must lie in the
   configuration. The smallest ring wins. Ties follow S10: the smallest sum
   of the two side faces, the longest neighbor, the input order.
3. If no configuration matches, S11 takes the open step of S10. It logs a
   warning, counts it in `SELECT-S11-F5-OPEN` and uses the S10 inverse with
   the inner switch.

A configuration and its mirror image have the same levels, so both count as
matches. The catalogue lists one of the two, and 317 of its 374 configurations
differ from their mirror image. The faces of a match must be distinct and meet
exactly as in the configuration, and no other adjacency between them is
allowed. The union is
then a disc and each deleted edge lies in no 2-edge cut. As in S10, every
merger that starts a wave produces an even face. S11 always reaches Theta
because step 3 is always available ([Theorem 2 of S10](reducible_first_even_waves-v1.md)).

The inverse of a step undoes its one or two mergers together, removes the
colors of the configuration and reads the word. While its level is positive it
follows the two-colored chains and makes a switch that lowers the level as
much as possible. An exact search then colors the configuration.

## 3. The catalogue

[`reducible_configurations.txt`](../../ct/reducible_configurations.txt) lists
374 configurations:

| Ring size | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Configurations | 1 | 1 | 5 | 15 | 70 | 282 |

They come from a rule, not from the maps tested. Start from one pentagon and
add faces of length at least five one at a time, keeping a disc with at most
$r$ outgoing edges. Stop at a configuration that is D-reducible and contains
an even step, and discard the ones that contain another one with fewer faces.
For each $r\le 11$ this process ends by itself, and the catalogue joins the
results. With $r=11$ alone it gives 370 configurations: four of ring size 10
contain one of ring size 11, but they stay in the catalogue because their ring
is smaller. The ring of size 6 is the Birkhoff diamond, and that of size 7 is
the diamond with one central hexagon.

- The search found no D-reducible configuration without an even step. Up to
  this size, the parity of the waves costs nothing.
- The process does not see a configuration that can only be grown through
  discs with a larger ring. One example is known, an octagon surrounded by
  eight pentagons with ring size 8. It contains a listed configuration of
  ring size 9.

`reducibility_levels()` computes the levels again in every run, for the
configurations it uses, and raises an error if a word has none. The study
script does it for the whole catalogue and repeats the enumeration. With
$r=11$ it examined 36 369 configurations and found the same list.

## 4. A certificate read from the graph

**Corollary 2.** If the S11 trace of a map has no open step, every coloring of
Theta lifts to the whole map.

The certificate is known before any color is assigned. S11 reports it at the
end of the reduction, and in the fields `certified` and `open_steps` of the
report. [Corollary 5 of S10](reducible_first_even_waves-v1.md) is the special case in which the
only configuration is the diamond.

## 5. Measurements

"Certified" counts the maps whose S11 trace has no open step. All these maps
were also recolored.

| Maps | Certified | Largest ring used |
| --- | ---: | ---: |
| All 35 702 maps with 12–25 faces, no face below five, 3-connected dual | **35 702** | 8 |
| The same maps up to 23 faces in two more input orders | **6 062 of 6 062** | 8 |
| The 305 such maps with 23–26 faces on which a Kempe rotation can close, 13 orders each | **3 965 of 3 965** | 7 |
| 60 `-r1` maps, 150 faces | **60** | 8 |
| 30 `-r1` maps, 500 faces | **30** | 9 |
| 6 `-r1` maps, 1500 faces | **6** | 9 |
| 25 `-r2` maps, 150 and 500 faces | **25** | none needed |
| 10 `waterworld` maps, 17–9249 faces | **10** | 9 |
| 2 reference maps, about 8000 faces | **2** | 9 |
| 15 icosahedral maps, 12–642 faces | **15** | 11 |
| 280 icosahedral maps with 10–60 random edge flips, 72–362 faces | **280** | 10 |

The ring of size 6 alone, as in S10, certifies none of 40 `-r1` maps with 150
faces and 6559 of the 7290 maps with 24 faces.

**The critical map of S10.** On the map with 27 faces in
[`s10-inner-switch-27.planar`](../../ct/examples/planar/s10-inner-switch-27.planar),
S10 needs an inner switch at a (5,7) deletion. S11 starts with a (5,5)
deletion inside the configuration of ring size 7, and the trace is certified.

**Isolated pentagons.** Icosahedral maps have twelve pentagons far apart, and
only hexagons besides them. With ring sizes up to 10, the first step is open
on all the maps of this kind tested with 92 faces or more. The only
configuration of the catalogue with a single pentagon covers it: a pentagon
with six hexagons, ring size 11.

**Perturbed colorings.** The inverse was also run after random Kempe switches
before every certified step, and once for every coloring of the smaller graph
on five small maps. It never failed. The largest number of rounds was 5.

**Mirror images.** The first version of S11 matched each configuration in one
orientation only. Its colorings were correct, but it could miss a match and
use a larger ring or an open step. This table was measured again after the
correction, and the certified counts did not change.

**Cost.** S11 changes one map in place. A merger changes at most four faces, and
only the pentagons near them are matched again, so a certified step costs
$O(\log n)$ plus the length of the changed faces. An open step reads the whole
map. The first version rebuilt the whole state after each merger, as S10 still
does. The mergers of the two versions are the same on all the 508 traces
compared.

| Map | Faces | Reduction | Reconstruction |
| --- | ---: | ---: | ---: |
| `-r1` | 1500 | 0.6 s | 0.2 s |
| `-r1` | 4000 | 2.1 s | 0.6 s |
| `-r1` | 8000 | 4.3 s | 1.1 s |
| `-r1` | 16000 | 9.1 s | 2.5 s |
| `waterworld-4` | 9249 | 1.9 s | 1.0 s |
| Icosahedral, isolated pentagons | 5762 | 17.0 s | 3.2 s |

With several processes running together, the first version took 409 seconds on
`waterworld-4`, reconstruction included. The reconstruction follows Kempe chains,
whose length can grow with the map. No bound better than the quadratic one is
proven for it.

## 6. What remains open

The success of S10 depends on the coloring that arrives at an open step. S11
replaces this with a question on graphs only: does every bridgeless plane cubic
map with no face below five contain a configuration of the catalogue? A positive
answer would mean that the catalogue is *unavoidable*, and would prove the Four
Color Theorem. The answer is negative.

**Proposition 3.** The catalogue is not unavoidable. The map with 192 faces in
[`s11-open-step-192.planar`](../../ct/examples/planar/s11-open-step-192.planar)
has no face below five and contains no configuration of the catalogue, in
either orientation.

*Proof.* A finite check. Every configuration of the catalogue contains an even
pentagon step, so S11 finds a match whenever one occurs. It finds none in the
map or in its reflection. A second search, which places each configuration
face by face and does not look for a step, gave the same answer. $\square$

The map has 72 pentagons, 60 hexagons, 60 heptagons and the rotations of the
icosahedron as symmetries. It has no short separating cycle that would allow
another reduction: its dual triangulation is internally 6-connected. S11
colors it. Only step 1 is open, and the S10 inverse undid it in every run, also
with 28 random input orders. A step inside a D-reducible configuration of ring
size 12, with nine faces, exists there too.

The map comes from a random search among maps with a prescribed symmetry group.
The same search found no example with 72–162 faces, but it is not exhaustive,
so a smaller one may exist. It found others with up to 492 faces. The search
program is not in the repository. The map in
[`primal_catalogue_obstruction-v1.md`](primal_catalogue_obstruction-v1.md)
avoids a different set of blocks: S11 certifies it, and the chains of two and
three copies too, starting from a configuration of ring size 8.

A larger ring is necessary in any case. One of the maps built by Edward F.
Moore contains no reducible configuration of ring size 11 or less, so an
unavoidable set of reducible configurations needs a ring of size 12 or more
([R. Wilson](https://celebratio.org/Haken_W/article/793)).

Two ways to close the gap remain:

- **Prove that an open step can always be undone.** S10 conjectured that one
  inner switch always leaves a closed rotation. This is false: on a
  [map with 87 faces](../../ct/examples/planar/s10-blocked-pentagon-87.planar)
  there is a coloring from which no sequence of switches undoes a step on one of
  the pentagons
  ([S10, Proposition 6](reducible_first_even_waves-v1.md#7-where-s10-can-still-stop)).
  S11 certifies that map, because its four pentagon steps lie in diamonds. But a
  map without configurations can contain such a pentagon too. Replace every
  vertex of the 87-face map that is not on the pentagon by a copy of the map of
  Proposition 3 without one vertex. The other old faces now have at least 14
  sides, while no face of the catalogue has more than 10. A configuration can
  contain neither them nor the pentagon, which meets only them, so it would lie
  inside one copy, against Proposition 3. By Lemma 7 of S10 the pentagon is still
  blocked. A proof must therefore use which step S11 takes, or which coloring
  arrives there.
- **Prove that a larger catalogue is unavoidable.** Steinberger found an
  unavoidable set of 2822 D-reducible configurations with ring sizes up to 16.
  The unavoidability holds for internally 6-connected triangulations, so a map
  with a short separating ring needs a different reduction, which cuts it in two
  pieces. The S12 strategy follows this way: it adds his configurations, which
  all contain an even step, and the cuts
  ([Short separating cycles](short_separating_cycles-v1.md)). It has no open step
  if his theorem holds.

## 7. Relation to known work

S11 contains no new proof of the Four Color Theorem. D-reducibility is due to
Heesch and the reduction by reducible configurations is the classical method.
What is specific here is its use inside the even waves of S9 and S10, with a
certificate for each map.

- [R. Wilson, Wolfgang Haken and the four-color problem](https://celebratio.org/Haken_W/article/793),
  on the maps of Moore.
- [J. P. Steinberger, An unavoidable set of D-reducible configurations](https://arxiv.org/abs/0905.0043).
- [Y. Inoue et al., The Four Color Theorem with Linearly Many Reducible Configurations and Near-Linear Time Coloring](https://arxiv.org/abs/2603.24880):
  D-reducible configurations only, and a coloring algorithm in $O(n\log n)$.

## 8. Reproducing the results

From `ct/`, with `PY=../.venv/bin/python` and
`STUDY=experiments/certified_waves_study.py`:

```bash
$PY 4ct.py -s11 -p examples/planar/s10-inner-switch-27.planar -o debug/s11
$PY 4ct.py -s11 -p examples/planar/s11-open-step-192.planar -o debug/s11-open
$PY -m pytest tests/test_selection11.py -q
$PY $STUDY catalogue --ring 10
$PY $STUDY --jobs 10 catalogue
$PY $STUDY coverage r1:150:1-60 r1:500:1-30 r1:1500:1-6 r2:150:1-20 r2:500:1-5
$PY $STUDY coverage ico:2:0-2 ico:3:0-3 ico:4:0-2 ico:5:0 ico:6:0 ico:8:0
$PY $STUDY coverage ico:2:1:10:1-60 ico:3:0:20:1-60 ico:3:2:30:1-60 ico:4:0:10:1-40 ico:4:2:60:1-40 ico:6:0:40:1-20
$PY $STUDY exhaustive 20 21 22 23 --shuffle 2 --perturb 1 --plantri PATH_TO_PLANTRI
$PY $STUDY exhaustive 24 25 --plantri PATH_TO_PLANTRI
```

The full enumeration takes several minutes, and the one with ring sizes up to
10 about ten seconds.
