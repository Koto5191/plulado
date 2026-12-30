# Remaining audit scope v248

Inventory of audit items v233-v247, classified as confirmed / partially confirmed / unconfirmed / unresolved / out of scope. Detail rows are in `priority442-remaining-audit-register.csv`; automatic check output is `priority442-scope-check.csv`.

- Confirmed within scope: v233 26 coordinate cases; dimension-0 36 combinations (33 realizable, 3 impossible); dimension-1 25 endpoint combinations (21 realizable, 4 impossible); checker-scope separation; main 42 edge tests; checker midpoint barycentric interior (14 sets); endpoints re-derived from OBJ; pair_no key matching; endpoint/midpoint numeric comparison; bary_match check; run.log exit-0 meaning (candidate-set agreement only at step 144).
- Partially confirmed: v238 cross-table checker (not every per-row attribute asserted); v240 seven-pair correspondence (endpoint attributes/labels were individual audit).
- Unresolved: the seven pairs still carry main `touching_only` versus checker `proper_crossing` on all 7; geometric dimension 1, relative interior interior/interior. Neither label is declared correct.
- Unconfirmed: whole-model safety, cause, design intent, repair direction.
- Out of scope here: formal adoption of the classification system (pending).

Dispositions: complete_in_scope 11, hold_judgment 3, additional_audit_needed 2 (label mismatch, safety/cause/intent/repair). No shape, classifier, specification, or existing-record change; no reclassification.
