# Short separating cycles: how S12 cuts a map in two, v1

[S11](certified_even_waves-v1.md) is complete if its open steps never occur.
One way to exclude them is a catalogue that every map must meet. Unavoidable
sets such as Steinberger's are proven only for the maps without short separating
cycles. This note treats the other maps. It shows how to cut them in
two smaller maps, color these one after the other, and glue the colors with a
guarantee.

S11 does not use any of this. The S12 strategy follows the extended rule of §7
with the catalogue of §8. The program is
[`even_face_wave_unavoidable.py`](../../ct/even_face_wave_unavoidable.py), with
the cuts in [`short_cuts.py`](../../ct/short_cuts.py).

| Claim | Status |
| --- | --- |
| A cut matters to S11 only where no other step is available | Proven, §2 |
| A map with a short splitting cut can be colored from one coloring of each side | Proven, §4 |
| Some maps have an open S11 step, and splitting them gives a complete certificate | Proven on one example, with a finite check, §5 |
| The number of splits is less than the number of vertices | Proven, §6 |
| With splits, a catalogue is only needed for maps without splitting cuts | Proven, §7 |
| Steinberger's 2822 configurations are D-reducible and have an even step | Proven with a finite computation, §8 |
| With them and the splits, S12 never takes an open step | Follows from Steinberger's theorem, whose proof is not checked here, §8 |

The idea of the cut is classical. Birkhoff proved in 1913 that a smallest
counterexample to the Four Color Theorem has no short separating cycle. What
this note adds for S11 is the explicit choice of the smaller maps, the bounds
and the relation with its certificate.

## 1. Cuts and sides

$G$ is a bridgeless plane cubic graph with $n$ vertices. A set $S$ of vertices
gives the cut $\delta(S)$, made of the edges with one end in $S$. The other
side is $T$. When both sides are connected, the $k$ edges of the cut cross a
closed curve in a cyclic order. The curve runs through $k$ faces, and these
form a separating cycle of length $k$ in the dual triangulation. The number of
faces that lie completely on the side $S$ is
$$f(S)=\frac{|S|-k}{2}+1 .$$

Some cuts are always present: around a vertex ($k=3$), an edge ($k=4$), a path
of three vertices or a pentagon ($k=5$). To leave them out, a cut with $k\le 5$
edges is called **splitting** when each side has at least

| $k$ | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: |
| Vertices on each side | 2 | 3 | 4 | 7 |
| Complete faces on each side | 1 | 1 | 1 | 2 |

If all faces of $G$ have length at least five, $G$ has no splitting cut exactly
when its dual triangulation is internally 6-connected.

## 2. Which cases S11 already covers

The guarantee of an S11 step ([Theorem 1](certified_even_waves-v1.md)) makes no
assumption on the cuts of the map. The step is valid with any number of short
separating cycles, near the configuration or far from it. So a cut matters only
when S11 has nothing else to do.

| Situation | Covered by S11? | How |
| --- | --- | --- |
| One side is a digon, a triangle or a quadrilateral | Yes | The step on faces below five |
| The map contains a configuration of the catalogue, whatever its cuts | Yes | The certified step |
| All 35 702 maps with 12–25 faces, no face below five and 3-connected dual | Yes, observed | S11 certified each of them, with or without cuts |
| All faces have length at least five, no configuration, and a splitting cut exists | **No** | S11 takes an open step. The cut of §4 replaces it |
| All faces have length at least five, no configuration and no splitting cut | **No** | The larger catalogue of §8 covers it |

The fourth row is not empty: §5 gives an example.

## 3. Closing one side

The plan is to replace $T$ by a very small piece. This gives a smaller map
$S^+$, and in the same way $T^+$. The pieces are these. The edges of the cut
are numbered $0,\dots,k-1$ in cyclic order.

| $k$ | Closing | Words of the cut edges that it allows |
| --- | --- | --- |
| 2 | Join the two edges | $aa$ |
| 3 | One vertex | $abc$ |
| 4 | Join 0 with 1, and 2 with 3 | $aaaa$, $aabb$ |
| 4 | Join 1 with 2, and 3 with 0 | $aaaa$, $abba$ |
| 4 | Two adjacent vertices, one on 0 and 1, one on 2 and 3 | $abab$, $abba$ |
| 4 | Two adjacent vertices, one on 1 and 2, one on 3 and 0 | $abab$, $aabb$ |
| 5 | A pentagon | The two single colors are next to each other |
| 5 | A vertex on $i,i+1,i+2$, and the other two edges joined | The single colors are two of $i,i+1,i+2$ |
| 5 | A path of three vertices on $\{i,i+1\}$, $i+2$, $\{i+3,i+4\}$ | One single color in $\{i,i+1\}$, the other in $\{i+3,i+4\}$ |

Words are counted up to a renaming of the colors. By parity they are all the
words that a Tait coloring can give. With five edges the colors are always
$a,a,a,b,c$, so a word is the pair of positions of the *single colors* $b$ and
$c$. There are ten pairs: five of adjacent positions and five of non-adjacent
ones.

**Lemma 1.** Let $k\le 5$ be the smallest size of a splitting cut of $G$, and
let $S$ be one side of a cut of that size. Every closing $S^+$ is a loop-free
bridgeless plane cubic graph, and it has fewer vertices than $G$.

*Proof.* The closings have at most 0, 1, 2 and 5 vertices for $k=2,3,4,5$, and
$|T|$ is larger.

*Case $k=2$.* If the two edges had the same end in $S$, the third edge there
would be a bridge of $G$. So the new edge is not a loop. A cut of $S^+$ that
avoids the new edge is a cut of $G$, and has at least two edges. A cut that
contains it uses $m$ edges inside $S$, and $G$ has a cut with $m+1$ edges. So
$m\ge 1$ and the cut of $S^+$ has at least two.

*Case $k\ge 3$.* Every 2-edge cut is splitting, so $G$ has none. Suppose that
$S$ is the union of two nonempty parts $X,Y$ joined by $m\le 1$ edges. Let $x\le
y$ be the numbers of cut edges at $X$ and at $Y$, with $x+y=k$. Then
$|\delta(X)|=x+m$ and $|\delta(Y)|=y+m$.

- If $x\le 1$, then $|\delta(X)|\le 2$, which is impossible.
- If $x=2$ and $m=0$, then $|\delta(X)|=2$, which is impossible.
- If $x=2$, $m=1$ and $k=4$, both parts have a 3-edge cut, and its other side
  contains $T$. It is not splitting, so both parts are single vertices and
  $|S|=2$, against $|S|\ge 4$.
- If $x=2$, $m=1$ and $k=5$, then $X$ is a single vertex for the same reason,
  and $|\delta(Y)|=4$ with $|Y|\ge 6$. This is a splitting 4-edge cut, against
  the choice of $k$.

So $S$ is connected and has no bridge. Two cut edges cannot share an end $v$ in
$S$: the parts $\{v\}$ and $S\setminus\{v\}$ would be joined by at most one
edge. Joining two cut edges therefore gives no loop. A cut of $S^+$ that
separates $S$ has at least two edges inside $S$. A cut that keeps $S$ on one
side separates some vertices of the small piece, and in each piece of the table
at least two edges leave every such set. $\square$

## 4. Coloring the two sides

A coloring of $S^+$ gives a coloring of the edges of $S$ and a word on the cut.
Kempe switches *inside $S$* change the word. The chains between cut edges lie
in a disc and do not cross.

**Lemma 2.** Let $k=4$. From any coloring of $S$, one switch inside $S$ gives a
second word, and the two words together are exactly the words of one closing.

*Proof.* Take the color $a$ of edge 0. Let $b$ be the other color in the word,
or any other color for $aaaa$. All four edges have colors $a$ and $b$. The
$ab$ chain from edge 0 ends at 1 or 3, because a chain to 2 would separate 1
from 3. Switching it gives:

| From | If it ends at 1 | If it ends at 3 |
| --- | --- | --- |
| $aaaa$ | $aabb$ | $abba$ |
| $aabb$ | $aaaa$ | $abab$ |
| $abba$ | $abab$ | $aaaa$ |
| $abab$ | $abba$ | $aabb$ |

Each pair made of a word and its result is a row of the table in §3. $\square$

**Lemma 3.** Let $k=5$. Suppose that the word of a coloring of $S$ has its
single colors on adjacent edges. Then switches inside $S$ produce all the words
of at least one closing. At most nine switches are needed.

*Proof.* Let $R$ be the set of the words that switches can reach, written as
pairs of positions. Take a pair $\{i,j\}$ in $R$, with color $b$ on $i$. The
$ab$ chain from $i$ joins two of the four edges other than $j$. As in Lemma 2,
it ends at one of the two edges next to $i$ in the cyclic order *without $j$*.
Switching it moves $i$ there and keeps $j$. So, for each pair in $R$ and each
of its two positions, $R$ contains at least one of the two results.

If $R$ contains the five adjacent pairs, it contains the words of the pentagon.
Otherwise some adjacent pair is in $R$ and a neighboring one is not. Up to a
rotation and a reflection, $\{0,1\}\in R$ and $\{0,4\}\notin R$.

- Keep 0 and move 1. The result is $\{0,2\}$ or $\{0,4\}$, so $\{0,2\}\in R$.
- Keep 1 and move 0. The result is $\{1,2\}$ or $\{1,4\}$.
- Keep 2 in $\{0,2\}$ and move 0. The result is $\{1,2\}$ or $\{2,4\}$.

If $\{1,2\}\in R$, then $R$ contains the three pairs of $0,1,2$. These are the
words of the closing with a vertex on $0,1,2$. If $\{1,2\}\notin R$, then $R$
contains $\{0,1\},\{0,2\},\{1,4\},\{2,4\}$, the pairs with one position in
$\{1,2\}$ and the other in $\{4,0\}$. These are the words of the closing with a
path. A switch is made only when it gives a new word, and there are ten.
$\square$

The assumption on the first word is needed for this argument. The five
non-adjacent pairs form a set from which the switches may never leave, and no
closing has its words inside that set. A pentagon as first closing avoids it.

**Theorem 4.** Let $k\le 5$ be the smallest size of a splitting cut of $G$, with
sides $S$ and $T$.

1. Color $S^+$. For $k=5$ close $S$ with the pentagon. For $k=4$ any closing is
   good.
2. For $k\ge 4$, use Lemma 2 or Lemma 3 to find a closing whose words can all be
   reached from this coloring of $S$. Use it to close $T$. For $k\le 3$ there is
   only one closing.
3. Color $T^+$.

Then $G$ has a Tait coloring that agrees with that of $T^+$ on $T$. This holds
for *every* coloring found in steps 1 and 3.

*Proof.* The coloring of $T^+$ gives one of the words of its closing. Some
switches inside $S$ give the same word, up to a renaming of the colors in $S$.
After the renaming the two colorings agree on the cut. The edges at each vertex
of $G$ are colored as in $S^+$ or as in $T^+$. $\square$

Two colorings are therefore enough, one for each side. The second small map is
chosen *after* the first coloring. For $k\ge 4$ the argument above needs this: a
finite check shows that, for every two closings fixed in advance, there are two
disjoint sets of words in which the switches could keep the two sides.

## 5. An example where the cut is needed

Take the map with 192 faces of
[`s11-open-step-192.planar`](../../ct/examples/planar/s11-open-step-192.planar),
which contains no configuration of the catalogue. Remove the edge between the
vertices 1 and 2, with its two ends. Four edges remain open, at the vertices
$3,5,15,100$ in cyclic order. Take two copies of this piece and join
$3-3'$, $5-100'$, $15-15'$ and $100-5'$.

**Proposition 5.** The result is a map with 380 faces, none below five. S11 has
an open step on it. Splitting it along the four edges gives two maps on which
the S11 trace has no open step, for every coloring of the first one.

*Proof.* The first part is a finite check: the 380-face map contains no
configuration of the catalogue in either orientation, so step 1 of S11 is open.
Another check shows that it has no splitting cut with two or three edges, so
Theorem 4 applies with $k=4$.
The four closings of one copy give these S11 traces:

| Closing of a copy | Faces | Open steps |
| --- | ---: | ---: |
| Join 3 with 5, and 15 with 100 | 191 | 0 |
| Join 5 with 15, and 100 with 3 | 191 | 0 |
| Vertices on 3, 5 and on 15, 100 | 192 | 0 |
| Vertices on 5, 15 and on 100, 3 (the original map) | 192 | 1 |

Close the first copy by joining 3 with 5 and 15 with 100. Its word, in the order
$3,5,15,100$, is $aaaa$ or $aabb$. By the table of Lemma 2, the second word is
$aabb$, $abba$, $aaaa$ or $abab$, and the pair is never $\{abab,abba\}$. That
pair belongs to the closing with vertices on 3, 5 and on 15, 100. In the second
copy the same cut edges end at $3',100'$ and at $15',5'$, so this is the
closing that gives back the original map. All the others have no open step.
$\square$

So splitting is not only a tool for the proof. With the catalogue of S11 it
certifies a map that S11 alone does not. The coloring found by S11 on the
380-face map was correct anyway, but no theorem promised it in advance.

The example does not show that splitting is still needed with a larger
catalogue. With the one of §8, S12 certifies both maps without a split. We know
no map without faces below five where S12 needs one.

## 6. Size and number of the pieces

**Lemma 6.** Suppose that all faces of $G$ have length at least five and that
$k\le 5$ is the smallest size of a splitting cut. Then each side of such a cut
has at least 12, 13, 12 and 15 vertices for $k=2,3,4,5$.

*Proof.* *Case $k=2$.* $S^+$ has $|S|/2$ faces inside $S$, all of length at
least five, and two faces at the new edge, of lengths $l_1,l_2$. The sum of
$6-\text{length}$ over all faces is 12, so over the inner faces it is
$l_1+l_2$. Each inner face gives at most 1, so $|S|\ge 2(l_1+l_2)$. If
$l_1+l_2\le 5$, one of the two faces is a digon and the other has length 2 or 3.
Length 2 gives Theta, whose third face is a digon inside $S$. Length 3 gives a
vertex joined to both ends of the new edge, and its third edge is a bridge. So
$l_1+l_2\ge 6$.

*Case $k\ge 3$.* By the proof of Lemma 1, $S$ is connected and bridgeless, so
its outer boundary is a cycle. It has $k+q$ vertices, where $q$ of them send
their third edge inward. Let $I$ be the set of the other vertices of $S$. Then
$|S|=k+q+|I|$, and Euler's formula gives
$$\sum_{\text{faces inside }S}(6-\text{length})=6-k+q\;\le\; f(S)=\frac{q+|I|}{2}+1 .$$
Hence $|I|\ge q+10-2k$. For $k=3,4$ this makes $I$ nonempty. For $k=5$ an empty
$I$ would give $q=0$ and $|S|=5$, against $|S|\ge 7$. At most $q$ edges leave
$I$, and $G$ has no cut with fewer than three edges, so $q\ge 3$.

- $k=3$: $|S|\ge 3+3+7=13$.
- $k=4$: $|S|\ge 4+3+5=12$.
- $k=5$: here $|I|\ge q\ge|\delta(I)|$. If $|\delta(I)|$ were 3 or 4, then $|I|$
  would be at least as large and the cut would be splitting, against the choice
  of $k$. So $q\ge 5$, $|I|\ge 5$ and $|S|\ge 15$. $\square$

The bound for $k=5$ is reached by a pentagon surrounded by five pentagons.

**Proposition 7.** If a trace is split only when all faces have length at least
five, it has fewer than $n$ splits, and all the traces together have fewer than $6n$
mergers.

*Proof.* The two closings add at most 10 vertices together. Give each map the
weight $\max(0,n-10)$. By Lemma 6 both pieces have positive weight, and the two
weights add up to at most the weight of the map. A merger does not increase the
weight. By induction, a map of weight $w\ge 1$ has at most $w-1$ splits, and one
of weight 0 has none. Every merger removes two vertices, and the splits add at
most $10n$ to the initial $n$, so there are at most $11n/2$ mergers. $\square$

Without open steps the time stays polynomial, since a splitting cut can be found
by trying all cycles of at most five faces, as S12 does. This note does not look
for the best way to do it.

## 7. The rule of S12

S12 takes the first possible case:

1. a face below five: the S10 step;
2. a configuration of the catalogue: the certified step;
3. a splitting cut: Theorem 4 on a cut of the smallest size;
4. otherwise, the open step.

The reduction would become a tree with one branch for each side. S12 keeps one
trace: it goes on with the larger side as $S$, closed by the pentagon for $k=5$
and by the first closing of the table for the other sizes. The reconstruction
comes back to the split with a coloring of $S^+$. It then chooses the closing of
$T$, reduces and colors $T^+$ in the same way, and joins the colors. The map
$T^+$ has at most $n/2+5$ vertices, so $n-10$ is at least halved and splits are
nested at most $\log_2 n$ times.

**Corollary 8.** Suppose that a catalogue of D-reducible configurations has this
property: every map without faces below five and *without splitting cuts*
contains a configuration of the catalogue with a step that leaves no bridge.
Then S12 with this catalogue colors every bridgeless plane cubic graph and never
takes an open step.

*Proof.* Case 4 never occurs. Every case leads to maps with fewer vertices, and
each can be inverted for every coloring: by the results on S10 and S11 for cases
1 and 2, and by Theorem 4 for case 3. $\square$

Without such a catalogue the certificate changes in one respect. S11 knows
before coloring whether the trace is certified. After a split with $k\ge 4$ the
second map depends on the colors of the first. To know the answer in advance,
all the closings that the colors may select must be certified, as in
Proposition 5.

A split is not a merger, so it is not part of an even wave. Each side starts its
own waves.

## 8. Steinberger's catalogue

[Steinberger](https://arxiv.org/abs/0905.0043) lists 2822 configurations, with
ring sizes 6–16, and proves that one of them appears in every internally
6-connected triangulation. These are the maps that remain after the splits. The
list is the file `U_2822.conf` attached to his paper. S12 needs three more
properties, and all of them hold.

**The match.** His Definition 3.3 asks for an *induced* subgraph with the
prescribed degrees. The faces of the match are then distinct and have no other
adjacency, which is the condition of S11 and S12.

**D-reducibility.** The program
[`d_reducibility.c`](../../ct/experiments/d_reducibility.c) computed the levels
of all 2822 configurations, and every word has one. The number of words that extend inside
agrees with the number written in the file, for every configuration.

**The step.** Every configuration contains an even pentagon step, so the waves
stay even. No odd step is needed.

| Ring size | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Steinberger | 1 | 1 | 5 | 15 | 58 | 184 | 473 | 740 | 745 | 439 | 161 |
| Of these, already in S11 | 1 | 1 | 5 | 15 | 58 | 184 | 0 | 0 | 0 | 0 | 0 |
| Highest level | 5 | 6 | 7 | 9 | 11 | 12 | 17 | 20 | 20 | 23 | 22 |

The S11 catalogue contains all his configurations with ring size up to 11. The
two lists were built in different ways, so this also supports both of them. The
other 2558 are new, and the two lists together have 2932 configurations. S12
reads the new ones from
[`reducible_configurations_large.txt`](../../ct/reducible_configurations_large.txt),
only when no configuration of S11 matches.

**Corollary 9.** With these 2932 configurations and the splits of §4, S12 colors
every bridgeless plane cubic graph and never takes an open step.

*Proof.* By Steinberger's theorem and the three properties, the joined catalogue
satisfies the hypothesis of Corollary 8. $\square$

The corollary rests on his theorem, which was proven with a computer. This note
does not repeat that part, the check of the discharging rules. The result is a
complete algorithm that follows the classical proof. It is not a new proof of
the Four Color Theorem.

**Large rings without tables.** S11 stores the level of every word. With ring
size 16 there are more than ten million words. The table is not needed to undo a
step. A search that tries the available switches, starting from the current
coloring, must meet a word that extends: from every other word some switch
lowers the level. The levels are needed once, to prove that the configuration is
D-reducible. S12 undoes all its certified steps with this search.

**Credit.** The 2558 configurations with ring sizes 12–16 are Steinberger's
work, taken from the ancillary file of his paper and rewritten in the notation
of S11. The file states no licence, and the licence of this repository does not
cover them. The other 374 were enumerated independently.

## 9. Checks

The proofs above do not depend on these checks, except for Proposition 5 and
Corollary 9. The commands run from `ct/`.

- **Words.** An enumeration of all sets of words closed under the switches found
  9 sets for $k=4$ and 153 for $k=5$. Each contains the words of a closing, with
  one exception: the five non-adjacent pairs of Lemma 3. The tests in
  [`test_selection12.py`](../../ct/tests/test_selection12.py) repeat it.
- **Reducibility.** The program gives the same number of words for each level as
  `reducibility_levels()` on 42 configurations of the S11 catalogue, and rejects
  3 that are not reducible. All 2932 configurations are D-reducible. The check
  takes about a minute with ten processes:

  ```bash
  uv run --python ../.venv/bin/python python experiments/unavoidable_waves_study.py --jobs 10 catalogue
  ```

- **Splits.** Small maps without faces below five were joined along cuts with 2
  to 5 edges. S12 ran on them without any configuration, so it had to split:

  ```bash
  uv run --python ../.venv/bin/python python experiments/unavoidable_waves_study.py splits --count 1500
  uv run --python ../.venv/bin/python python experiments/unavoidable_waves_study.py splits --count 300 --pieces 6 --perturb 5
  ```

  | Maps | Pieces of each | Splits with 2, 3, 4, 5 edges | Nested at most | Correct colorings |
  | ---: | ---: | --- | ---: | ---: |
  | 1500 | 2 | 369, 362, 381, 396 | 2 | 1500 |
  | 300 | 6 | 375, 415, 358, 333 | 3 | 300 |

  The second row also has random switches before each split. With four edges the
  first closing leaves three possible closings for the second side, and with five
  edges it leaves all eleven. Each of them was used. These runs contain many open steps, because no
  configuration was available. They test the splits, not the guarantee.
- **Every first coloring.** On 16 joined pairs of dodecahedra, the split was
  restored from every coloring of the closed side in the trace, up to the names of
  the colors.
- **The 380-face map.** With the catalogue of S11, S12 splits it once, along the
  four edges of §5, and all steps on the two sides are certified. With the full
  catalogue it needs no split.
- **Whole traces.** With the full catalogue every step was certified, no split
  was needed and all colorings were correct on 124 maps of several kinds, and on
  700 maps made of three pieces joined along short cuts:

  ```bash
  uv run --python ../.venv/bin/python python experiments/unavoidable_waves_study.py coverage r1:200:1-60 r1:500:1-20 r2:300:1-20 ico:3:2:30:1-20 ico:4:2 ico:5:0 ico:6:0 examples/planar/s11-open-step-192.planar
  uv run --python ../.venv/bin/python python experiments/unavoidable_waves_study.py splits --count 700 --pieces 3 --perturb 5 --catalogue full
  ```

  Only the 192-face map used a ring size above 11, and only once.
- **Steps with large rings.** `coverage --ring N` tries the ring size N first. On
  four maps, with N from 12 to 16 and random switches before each step, S12
  undid 438 steps with ring size 12 or more. The search never needed more than
  two rounds.

## References

- G. D. Birkhoff, *The reducibility of maps*, American Journal of Mathematics 35
  (1913).
- N. Robertson, D. Sanders, P. Seymour, R. Thomas, *The four-colour theorem*,
  Journal of Combinatorial Theory, Series B 70 (1997).
- J. P. Steinberger, [An unavoidable set of D-reducible configurations](https://arxiv.org/abs/0905.0043)
  (2009), with the ancillary file `U_2822.conf`.
