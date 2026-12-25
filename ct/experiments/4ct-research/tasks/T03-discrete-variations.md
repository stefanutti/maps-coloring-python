# T03 — Discrete differential calculus of reductions

Read the plan and T00 baseline. Investigate whether studying changes induced by reductions, rather than isolated edge features, yields useful information.

1. Specify a set of oracle-blind graph observables: face parity and size distributions, regional curvature, cuts/connectivity, reducible configurations, wave boundaries and reduction provenance. Use global curvature invariants as controls; a constant observable cannot rank candidates.
2. Implement D_e F(G)=F(R_e(G))−F(G). Validate exact values on small graphs and special reduction cases. Record runtime overhead.
3. For commuting admissible reductions with well-defined edge identities, implement the mixed second difference given in the plan. For order-dependent reductions, compare ordered paths and document missing or changed operations separately.
4. Measure interactions as a function of distance in the reference graph, wave membership and eventual reconstruction behavior. Contrast near versus remote reductions and account for changes in admissibility. Use oracle data only for offline evaluation.
5. Evaluate first-order, second-order and combined structural policies against baseline under equal computational budgets. Explore potential functions, path dependence and discrete gradients only with precise definitions; test monotonicity against counterexamples.

**Completion:** validated discrete operators, interaction measurements, predictive and computational comparisons, counterexamples, and a conclusion on the added value of each order of variation.
