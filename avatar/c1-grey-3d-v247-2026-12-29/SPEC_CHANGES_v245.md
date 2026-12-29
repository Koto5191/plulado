# v245 changes

- No specification text change.
- Added `priority439_key_match.py`: matches geometry, barycentric, and endpoint records by `pair_no` key (not row order), explicitly verifies `pair_no`/`face1`/`face2` across all three, checks no missing/duplicate pairs, and confirms endpoint/barycentric results unchanged.
- README and AUDIT_SUMMARY headings aligned to v245.
- No shape, classifier, checker, specification, or existing-record change. No reclassification; neither label declared correct; 7 mismatches not resolved; formal adoption pending.
