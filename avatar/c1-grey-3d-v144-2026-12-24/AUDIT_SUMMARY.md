# Audit summary v144

## Submission identity

- `c1-grey-3d-v144.obj` is byte-identical to the v143 OBJ.
- V144 adds `SHARED_PAIR_AUDIT_PLAN.md` and updates audit records for the plan stage. It does not change vertices, faces, or shape.
- The folder contains 37 submitted files. `SHA256SUMS.txt` lists SHA-256 values for the other 36 files and excludes itself by design.
- `run.log` is the actual v144 execution record for the ten-step procedure in `README.md`; it is not a v141 or v143 log carried forward.
- Face and vertex numbers are 0-based. The OBJ has 19,125 vertices and 37,574 faces: 22,406 main faces and 15,168 non-main faces under the maximum-vertex-index split documented in `README.md`.

## Confirmed scoped results

- Zero-area faces: 656. Their recorded cause class is distinct vertex indices with only two distinct coordinates; design intent remains unconfirmed.
- Duplicate-coordinate groups: 20.
- Main non-shared intersections found in the scoped check: 9.
- Main shared-one-vertex opposite-edge interior hits: 8.
- Non-main shared-one-vertex hits: 44, classified as 42 duplicate-coordinate-edge cases and 2 boundary-segment cases, with 0 interior cases in that scoped classification.
- Non-main non-shared hits: 2,343, partitioned into:
  - 1,007 pairs involving a zero-area face;
  - 927 normal-face pairs with exactly one common coordinate;
  - 409 normal-face pairs with no common coordinate.
- The 1,007, 927, and 409 classes are pairwise disjoint and together account for all 2,343 pairs in that scoped list.
- Regenerated 1,007 and 927 pair lists match their classified lists.
- Shared-index face pairs: 232,343 total, consisting of 176,318 pairs sharing one vertex index and 56,025 pairs sharing two vertex indices. No pair shares three vertex indices, and no main/non-main pair shares a vertex index.
- All-face AABB-overlap candidates: 335,765 under the AABB extraction definition.

## The 815 records and 409 pairs

These numbers describe different aggregation levels and are not contradictory:

- `hits409-detail.csv` contains 815 detailed detection records for the 409 priority face pairs.
- Of those records, 808 are normal records and 7 are boundary-classified records, so 808 + 7 = 815.
- Aggregating the records by unique face pair gives 409 pairs.
- Of those pairs, 404 contain normal records and 5 are boundary-only pairs, so 404 + 5 = 409.
- Boundary classification uses `min_bary < 1e-8`. It is numerical and does not prove exact geometric boundary contact.

## Main/non-main candidate and hit counts

- 439,802 is the spatial-grid candidate count from `check_cross.py`.
- 9,433 is the AABB-overlap candidate count used by the sweep/SAT route.
- These candidate counts come from different extraction methods and must not be read as the same kind of candidate count.
- Cross, Sweep, and SAT each report the same 1,031 main/non-main hit pairs, and their hit CSV files agree.
- This agreement has an independence limitation: Cross and Sweep extract candidates differently but use related segment/triangle intersection logic, while SAT receives Sweep's 9,433 candidate pairs. The result is therefore not three fully independent geometric verifications and not a complete whole-mesh audit.

## Reproduction

Use only the ten-step formal procedure in `README.md`, in the order recorded in `run.log`:

`detail1007.py` → `detail927.py` → `detail409.py` → `aggregate409.py` → `check_cross.py` → `sweep_check.py` → `sat_check.py` → `independent_check.py` → `aabb.py` → `shared_pairs.py`

Individual script runs are partial checks and do not replace that whole-folder procedure.

## Shared-pair plan stage

- `SHARED_PAIR_AUDIT_PLAN.md` defines index-shared, exact coordinate-shared, and coordinate-only pairs; proposes exact scaled-integer enumeration, an independent reconciliation route, and exact overlap-dimension classification for coordinate-only pairs.
- Pilot enumeration in the plan found 279,879 coordinate-shared pairs and 47,536 coordinate-only pairs. Those pilot counts are planning evidence only and are not yet an audited pass or a formal conclusion.
- Implementation should proceed only after review of the definitions, submission size, and stage scope in the plan.

## Unresolved items

The following remain unresolved and are not passed:

- Complete geometric audit of all 37,574 faces.
- Exhaustiveness of shared-pair geometry, including identical coordinates under different vertex indices.
- General coplanar overlap.
- Endpoint-, edge-, or vertex-only contact.
- Duplicate-coordinate and zero-area-face design intent.
- Cause, body-part attribution, and design intent of the 409 priority pairs.
- Fully independent triangle-intersection verification.
- Formal adoption of the model.
