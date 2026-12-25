# T02 — Tensor networks and boundary coloring information

Read the plan and T00 baseline. Perform an independent literature review of established tensor methods for graph coloring; verify any proposed arithmetic tensor geometry source before considering its application.

1. Implement and test the local all-distinct cubic vertex tensor with three color indices. Contract internal edges to produce exact boundary extension counts/support on small regions. Check against enumeration, including multiedges and color permutations.
2. Define boundary interfaces for reductions, including four incident half-edges and wave boundaries. Compare extension feasibility before/after reduction under explicitly identified boundary variables. Do not equate a positive count with easy reconstruction.
3. Explore support size, rank/flattening rank, symmetries, compatibility, and exact versus compressed states. If relevant, augment tensors with connectivity pairings to distinguish Kempe paths that have identical boundary colors.
4. Measure whether these color-independent quantities predict direct extension, reconstruction difficulty or nonlocal Kempe behavior. Compare against structural baselines and analyze contraction complexity, memory growth and scalability.
5. Assess verified tensor geometry results for a concrete applicable theorem or observable. The arithmetic extension is optional; if no reliable source or relevant result is found, record that and continue with established methods.

**Completion:** validated tensor definitions and code, empirical and complexity results, counterexamples, and a decision on which observables (if any) justify further work. Preserve exact small-case tests and document compression errors.
