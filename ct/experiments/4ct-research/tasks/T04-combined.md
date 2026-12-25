# T04 — Combined symbolic, tensor and differential approach

Begin only after T01–T03 have documented decisions. Read their results and select only supported or explicitly unresolved hypotheses. Do not force integration of a failed method.

1. Define a shared state representing the retained reduction history, marked boundary variables and (where justified) symbolic Kempe connectivity. Define tensor-derived scalar observables or aligned vector states on it.
2. Apply first- and second-order discrete differences to these observables. For changing boundary interfaces specify transport/projection and validate that comparisons are meaningful. Study whether remote interactions become visible beyond simpler structural differences.
3. Design an oracle-blind reduction policy with explicit computational budget and fallback. Assess wave selection, unavoidable/reducible configurations and dependencies between removed edges. Preserve admissibility and separate direct extension from Kempe-assisted reconstruction.
4. Run ablations: history alone, tensor alone, differences alone, each pair and combined, where feasible. Use the same maps, seeds and comparable budgets; compare with T00. Quantify generalization, failure cases and memory/time trade-offs.
5. Formulate candidate invariants or sufficient conditions only after checking exact small cases and attempting falsification. Clearly separate any empirical improvements from proof obligations.

**Completion:** reproducible ablations and a decision on whether combination adds value beyond its components. If not, document why and recommend the strongest simpler approach or stopping.
