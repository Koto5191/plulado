# Manifest/CSV correspondence audit v272 (priority465)

Scope: v258-v270 `SHA256SUMS.txt` manifests versus `priority464-sha-value.csv`, keyed by (version, file). Duplicate rows, missing rows, and extra rows recorded separately in `priority465-manifest-csv-correspondence.csv`; expected-value agreement and record completeness (expected/actual/result present) also checked.

Result: manifest 6,682 entries, CSV 6,682 records, 6,682 rows all match. Expected mismatch 0, missing in CSV 0, extra in CSV 0, duplicate in manifest 0, duplicate in CSV 0, incomplete record 0. Per-version counts identical (490/494/498/502/506/510/514/518/522/526/530/534/538).

Exit-code correspondence: priority464 source returns 0 unconditionally (`return 0`, no `return 1`), so its exit code 0 alone does not prove audit pass; the CSV/output values carry the result. This v272 script exits nonzero when any correspondence problem is found, so its exit code reflects its result; this run had 0 problems and exit 0.

Limits: correspondence of records only. A04 individual confirmation not completed; A06 limited pass maintained; A13 unresolved; formal adoption pending; model safety not judged. Past files read-only; no SHA256SUMS regeneration/fix, no CSV correction, no automatic repair. This folder alone does not contain past version folders.
