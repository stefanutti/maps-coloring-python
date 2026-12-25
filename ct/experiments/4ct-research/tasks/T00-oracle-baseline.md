# T00 — Complete the oracle study

Read the research plan and inspect the current repository, including active research documents, scripts, data and unfinished experiments. Preserve the current approach; do not start tensor or differential experiments yet.

1. Identify the exact reduction and inverse operations, admissibility rules, existing oracle experiments, current results and unresolved questions. Verify them with code and tests rather than summaries alone.
2. Complete feasible outstanding baseline experiments. Record local structure, reduction sequence, reconstruction outcomes, Kempe switches and nonlocal effects. Distinguish the existence of a compatible coloring from success under the current reconstruction policy.
3. Establish reproducible train/validation/test splits and an oracle-blind policy interface. Check leakage using code inspection and tests (e.g., permuting or replacing oracle labels cannot alter a frozen policy's choices for the same input and seed).
4. Compare existing strategies with random admissible reductions and simple structural baselines. Capture counterexamples and multiple oracle colorings where feasible.
5. Freeze the baseline revision, dataset manifest and evaluation protocol. Update `STATE.md` and task `STATUS.md`.

**Completion:** the current study has a documented conclusion, or a precise blocker and an explicit account of which dependent experiments are affected. Provide a baseline report and reproducible commands. Do not silently abandon unfinished work or start T01–T04.
