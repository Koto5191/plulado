# priority465 anomaly-detection test v273 (priority466)

Method: isolated temporary environments only. Each case builds synthetic sibling folders v258-v271 (2 manifest entries per version), copies the unmodified priority465 script into a temp audit folder, runs it, and records expected vs actual detection and exit code in `priority466-anomaly-detection.csv`. No past real file was written; priority465 itself was not modified.

Cases (8, all pass): normal (no detection, exit 0); expected SHA mismatch; CSV record missing; extra CSV record; duplicate in manifest; duplicate in CSV; empty required field (incomplete_record); combined four anomalies at once (all four detected, none dropped, exit 1). Every anomaly case exited 1, the normal case exit 0. Duplicates were detected as duplicates, not confused with missing/extra. Empty fields were not treated as normal.

Limits: synthetic small data; detection categories are those priority465 defines. This does not prove detection of every possible CSV anomaly, nor actual-hash re-verification by priority465. A04 individual confirmation not completed; A06 limited pass maintained; A13 unresolved; formal adoption pending.
