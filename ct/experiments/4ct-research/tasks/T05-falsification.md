# T05 — Independent falsification and synthesis

Read the plan, prior decisions and experimental artifacts. Act as a skeptical reviewer rather than an advocate of the proposed method.

1. Audit oracle leakage, graph assumptions, inverse-operation correctness, edge provenance, experimental splits, budgets and reproducibility. Re-run representative experiments where feasible.
2. Search for counterexamples on small exhaustive or generated graph families and adversarial cases, including stalled waves and remote Kempe dependencies. Test multiple valid colorings; distinguish universal claims from claims about one coloring or one reconstruction policy.
3. Re-check any proposed monotone quantity, invariant or sufficient condition with explicit quantifiers and proof obligations. Verify cited results against primary sources. A success rate cannot establish universal validity.
4. Evaluate retained methods on held-out graph families and scaling regimes. If the holdout influenced development, disclose it and use a fresh holdout where feasible.
5. Produce a final synthesis: established results, refuted hypotheses, unresolved claims, limitations, costs, reproducible artifacts and prioritized next steps. Include negative results. Do not claim a proof of the Four Color Theorem unless all mathematical obligations have independently been established.

**Completion:** an audit report and evidence-backed research decision for each direction, with a precise list of open proof or computational obligations.
