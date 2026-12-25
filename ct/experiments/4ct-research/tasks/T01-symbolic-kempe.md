# T01 — Minimal reduction history and symbolic Kempe connectivity

Read the plan and T00 outcomes. Investigate whether tracking only removed edges can capture information relevant to distant Kempe connections, before colors are known.

1. Define the queries precisely: possible versus necessary bicolored path connections across marked half-edges, joint realizability, and prediction of direct or Kempe-assisted reconstruction. Define reference graph, color symmetry and boundary conventions.
2. Compare H0 (removed-edge IDs and order), H1 (plus endpoint provenance and reconnections), H2 (plus wave/perimeter metadata), H3 (plus symbolic connectivity states). Specify what remains accessible in the current graph and embedding; do not confuse full topology recovery with efficient inference.
3. Use small exact instances to enumerate valid Tait assignments and actual connectivity. For suitable disk boundaries investigate noncrossing pairings; for other topologies handle constraints explicitly. Compare symbolic predictions, including false positives and negatives. Search for equal-summary states with different answers to the target query.
4. Study how reduction operations merge, split or constrain potential Kempe connections. Track only affected records when possible. Quantify long-range effects using reference-graph distance and actual Kempe cycle span. Include multiple valid colorings of the same graph.
5. Test compact encodings and memory/time scaling. Validate independently against oracle data, with oracle-blind selection. Compare reconstruction metrics with the baseline.

**Completion:** give a precise statement of which queries each history level can answer, evidence or counterexamples, memory/runtime scaling and a decision on the smallest useful representation. If minimal history is insufficient, identify what extra information is needed for the counterexample rather than claiming global insufficiency without a defined information model.
