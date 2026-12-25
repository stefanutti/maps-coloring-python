# Four Color Theorem — Research plan

**Status:** exploratory research; no new proof is claimed.  
**Target repository:** `maps-coloring-python` (confirm actual repository structure before making changes).  
**Workflow:** complete the current oracle study first, then investigate separate approaches, then combine only those that provide evidence of additional value.

## 1. Research question

Can an admissible sequence of reductions of an initially uncolored, embedded cubic bridgeless planar graph be chosen using structural information alone, such that a valid Tait coloring can be reconstructed deterministically, or with less search and fewer Kempe switches than existing methods?

A local edge reduction can have nonlocal consequences during reconstruction: a bicolored Kempe cycle can connect distant regions. The main working hypothesis is that some of the information needed for reconstruction may be captured by a compact, color-independent history of removed edges and their reconnections. Tensor networks and discrete variations are alternative or complementary ways to characterize that information.

## 2. Non-negotiable research rules

- The reduction policy must never see the oracle coloring, including indirect access through color-dependent features, caches, IDs or evaluation outcomes for the same test instance. Oracle information may be used offline to generate hypotheses, train policies on designated training maps and evaluate predictions on separate maps.
- Reconstruction may use the actual colors of the reduced graph, as in an ordinary coloring algorithm. Distinguish deterministic reconstruction, bounded search, unbounded search and heuristic success.
- Use embedded cubic bridgeless planar multigraphs with explicit conventions for digons, loops, parallel edges and suppression. Verify admissibility after each operation. Do not assume simple-graph formulas apply to all intermediate multigraphs.
- Record edge provenance, embedding and the exact inverse operation. Never silently drop difficult maps or failed runs.
- Distinguish a theorem, a conjecture, an empirical correlation and a heuristic. Seek counterexamples rather than only confirming examples. Finite experiments do not prove the Four Color Theorem or any universal reconstruction claim.
- Verify literature against original sources. Treat claims about arithmetic tensor geometry as unverified until independently checked; the established tensor-network approach does not depend on that theory.

## 3. Research sequence

| ID | Task | Dependency | Decision at completion |
|---|---|---|---|
| T00 | Finish the current oracle-based study and freeze baselines | Existing repository | Baseline and open questions documented; no premature pivot |
| T01 | Minimal symbolic memory of reductions and potential Kempe connectivity | T00 | Which data are sufficient for each explicitly defined query? |
| T02 | Boundary tensor networks and coloring constraints | T00 | Which observables are informative and affordable? |
| T03 | Discrete differential calculus of graph reductions | T00 | Do first- and second-order signals improve predictions? |
| T04 | Combined symbolic/tensor/differential approach | T01–T03 decisions | Is there measurable complementary value? |
| T05 | Independent falsification and final synthesis | T04 or earlier negative decisions | Which claims survive, and which directions should stop? |

T01–T03 can run independently after T00, but use common datasets, definitions and evaluation protocols. Do not start all tasks merely because this plan exists. The user authorizes each task through its own prompt. Negative results are valid completion outcomes.

## 4. Mathematical framework

Let G be an embedded cubic bridgeless planar graph. R_e(G) is the existing admissible operation deleting edge e and suppressing the resulting degree-two vertices, with all special cases specified by the implementation. A Tait coloring assigns three edge colors such that the three incident edges at each vertex have distinct colors. Each color class is a perfect matching; each pair of colors induces disjoint alternating cycles.

**Waves.** Track the existing wave strategy and even face boundaries. For a simple admissible merge of faces of lengths p and q with the usual suppression, the merged length is p+q−4; validate assumptions before using this identity. Even boundaries admit an alternating edge assignment in isolation, but such an assignment need not extend to a valid global Tait coloring. Distinguish a potential bicolored cycle from one realized by a particular coloring.

**Minimal symbolic history.** Start with only the sequence of removed edge identifiers, then add endpoint/half-edge provenance and reconnections, then optional symbolic boundary connectivity. Compare the information retained at each level. A history sufficient to reconstruct topology need not provide an efficient method of predicting coloring or Kempe connectivity. For a fixed color pair and suitable disk boundary, investigate possible noncrossing endpoint pairings; generalize carefully to multiple boundaries and multiple color pairs. Do not assume independent feasibility of pairwise states.

**Boundary tensors.** Use the established nonnegative local tensor T(a,b,c)=1 if a,b,c are pairwise distinct, 0 otherwise, with indices in {1,2,3}. Contraction over internal edges gives a boundary table of extension counts; its support describes extendible boundary assignments. This is not by itself a complete encoding of Kempe connectivity. To distinguish connectivity, augment states with path pairings or equivalent data. Compare exact contraction with compressed or approximate representations; measure information loss, rank, symmetry, memory and contraction cost. Explore arithmetic tensor geometry only after verifying a precise relevant result independently.

**Discrete variations.** For a color-independent observable F, define D_e F(G)=F(R_e(G))−F(G). For two reductions that remain identifiable, admissible and commute up to the appropriate embedded isomorphism, define the mixed difference

D_f D_e F(G)=F(R_f(R_e(G)))−F(R_e(G))−F(R_f(G))+F(G).

For noncommuting reductions, retain both ordered paths and report unavailable operations, endpoint mapping and differences separately. Do not subtract boundary tensors with incompatible indices without explicit alignment. For scalar observables use the same definition on each state. Study nonlocal interaction and predictive value, not merely algebraic identities.

## 5. Shared experimental protocol

- Reuse existing datasets, oracle maps and graph generators. Freeze map IDs, seeds, splits and baseline revisions. Split by graph or graph family, not by reductions sampled from the same graph. Keep holdout colors inaccessible to policy code.
- Evaluate several valid colorings per graph where possible. A single oracle coloring does not characterize all valid colorings, and Kempe switches may not sample all coloring classes.
- Start with exhaustive small graphs or regions where practical; use larger maps for scaling and generalization. Include adversarial cases, F2/F3/F4 when admissible, F5+ maps, stalled waves, remote interacting reductions and known failures.
- Report direct extension rate, reconstruction success, Kempe switches/search budget, runtime, peak memory, reduction depth, and failures. For symbolic predictions report false positives/negatives or exact support agreement. Separate existence of an extension from finding one under a specified algorithm and budget.
- Measure nonlocality using graph distance in a defined reference graph, reduction provenance, boundary connections and the span of realized Kempe cycles. Compare nearby versus distant interactions and control for graph size and local structure.
- Compare against existing strategy, random admissible reduction and simple local features. Use paired runs, fixed seeds, uncertainty and ablations. Report unsuccessful and interrupted runs.

## 6. Durable task state and continuation protocol

Choose an existing compatible repository documentation location; otherwise use `research/`. Proposed layout:

```
research/
  RESEARCH_PLAN.md
  tasks/T00-...md ... T05-...md
  STATE.md
  results/T00/ ... T05/
  CONTINUE.md
```

Each task maintains `results/<ID>/STATUS.md` with: current status (`not_started`, `in_progress`, `blocked`, `completed`), exact question, dependencies, baseline commit, hypotheses, completed commands and artifacts, seeds and metrics, failures/counterexamples, interpretation, remaining work, and the next concrete action. Preserve experiments and reproducibility scripts. Keep `STATE.md` as a concise index of decisions and active work.

When the user says **continue / prosegui**, read the plan and current status, resume the next unfinished experiment, and update the checkpoint. Do not redo completed runs unless a documented reason exists. Do not stop after proposing an experiment if it is feasible and within the task scope. Work in bounded, reproducible increments; never pretend to have executed unavailable computations.

A task ends with a documented decision: **supported within tested scope**, **refuted**, **inconclusive with concrete blocker**, or **no practical advantage under tested conditions**. Record the evidence, limitations and recommended next step. Do not automatically switch to a new research direction without authorization. Do not push, publish or make destructive changes without explicit permission.

## 7. Bibliography to verify

Start from established work on Penrose tensor evaluations of planar cubic graphs; Tait colorings and perfect matchings; Tutte flow/chromatic polynomials and deletion–contraction; Gonthier's formal four-color proof and its chromogram terminology; boundary connectivity, planar matchings and Temperley–Lieb/chromatic algebras; finite differences, set-function derivatives, graph perturbation and combinatorial optimization. Record original sources and exactly what each result establishes. Any recent claim about arithmetic tensor geometry requires primary-source verification; do not rely on previous chat summaries as evidence.
