# Audit summary v147

## Submission identity

- `c1-grey-3d-v147.obj` is byte-identical to the v146 OBJ.
- V147 implements stage 3A all-mesh AABB candidate generation and prior-status partition. It does not change vertices, faces, or shape.
- The folder contains 50 submitted files. `SHA256SUMS.txt` lists SHA-256 values for the other 49 files and excludes itself by design.
- `run.log` is the actual v147 execution record for the sixteen-step procedure in `README.md`; it is not a v141 or v146 log carried forward.
- Face and vertex numbers are 0-based. The OBJ has 19,125 vertices and 37,574 faces: 22,406 main faces and 15,168 non-main faces under the maximum-vertex-index split documented in `README.md`.

## Confirmed scoped results

- Duplicate-coordinate degenerate faces: 656, defined by fewer than three distinct exact coordinates.
- Geometric zero-area faces: 656, defined by an exact zero integer cross product. Geometric zero-area faces without duplicate coordinates: 0, so there are no additional three-distinct-coordinate collinear faces in this OBJ. Design intent remains unconfirmed.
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

Use only the sixteen-step formal procedure in `README.md`, in the order recorded in `run.log`:

`detail1007.py` → `detail927.py` → `detail409.py` → `aggregate409.py` → `check_cross.py` → `sweep_check.py` → `sat_check.py` → `independent_check.py` → `aabb.py` → `shared_pairs.py` → `shared_coordinate_audit.py` → `shared_coordinate_audit_check.py` → `coordinate_only_classification.py` → `coordinate_only_classification_check.py` → `all_mesh_candidates.py` → `all_mesh_candidates_check.py`

Individual script runs are partial checks and do not replace that whole-folder procedure.

## Shared-pair stage 1 enumeration

- Exact coordinates were parsed as integers scaled by 1,000,000, with no tolerance or near-coordinate merging.
- Unique exact coordinates: 18,489.
- Coordinate-shared pairs: 279,879, consisting of 223,198 pairs with one common coordinate, 56,681 with two common coordinates, and 0 with three common coordinates.
- Index-shared pairs: 232,343, consisting of 176,318 pairs with one common index, 56,025 with two common indices, and 0 with three common indices.
- Coordinate-only pairs: 47,536, all with exactly one common coordinate and no common vertex index.
- Reconciliation: 232,343 + 47,536 = 279,879. Index-shared pairs absent from the coordinate-shared set: 0.
- Route A (`shared_coordinate_audit.py`) and independent route B (`shared_coordinate_audit_check.py`) agree exactly: missing 0, extra 0, value mismatches 0, duplicate rows 0 for both the full coordinate-shared list and the coordinate-only list.
- Therefore, under the exact coordinate-shared definition, the 232,343 index-shared pairs are not exhaustive; 47,536 coordinate-only pairs must be included.
- Stage 1 establishes enumeration only; stage 2 classification is reported separately below.

## Shared-pair stage 2 geometric classification

- All 47,536 coordinate-only pairs were classified by exact convex-hull intersection dimension.
- Point-only contact: 47,536.
- Segment overlap: 0.
- Area overlap: 0.
- Unresolved: 0.
- Hull pairs: segment/segment 11,720; segment/triangle 12,048; triangle/segment 12,048; triangle/triangle 11,720.
- All 47,536 pairs are non-main/non-main.
- Coplanar-or-collinear pairs under the definitions in `README.md`: 0; not coplanar-or-collinear: 47,536.
- Route A candidate-vertex classification and independent route B exact convex clipping agree exactly: missing 0, extra 0, mismatches 0, duplicate rows 0.
- This result means these coordinate-only pairs touch only at their shared coordinate point. It does not establish whole-mesh safety, contact exhaustiveness without a common coordinate, duplicate-coordinate intent, or formal adoption.

## Stage 3A all-mesh AABB candidates

- Exact scaled-integer x-sweep route A and independent y-sweep route B both generated 335,765 closed-AABB-overlap candidate pairs.
- Independent comparison: missing 0, extra 0, field mismatches 0, duplicate rows 0. The pre-existing `aabb_candidates.csv` also matches the exact candidate set, regions, and shared-index counts with missing 0, extra 0, mismatches 0, and duplicate rows 0.
- Candidate regions: main/main 174,043; main/non-main 9,433; non-main/non-main 152,289.
- Prior-status partition: index-shared but not fully geometrically classified 232,343; coordinate-only and classified point-only in stage 2: 47,536; no common coordinate and not yet geometrically classified: 55,886.
- No-common-coordinate candidates by region: main/main 30,020; main/non-main 9,433; non-main/non-main 16,433.
- Any intersecting or touching face hulls must have overlapping closed AABBs, so pairs outside this candidate set cannot intersect or touch. Candidate generation is therefore exhaustive for intersection/contact, but geometric classification inside the candidate set is not yet complete.

## Unresolved items

The following remain unresolved and are not passed:

- Geometric classification of 55,886 no-common-coordinate AABB candidates and completion of index-shared pair geometry beyond scoped checks.
- General coplanar overlap.
- Endpoint-, edge-, or vertex-only contact.
- Duplicate-coordinate and zero-area-face design intent.
- Cause, body-part attribution, and design intent of the 409 priority pairs.
- Fully independent triangle-intersection verification.
- Formal adoption of the model.
