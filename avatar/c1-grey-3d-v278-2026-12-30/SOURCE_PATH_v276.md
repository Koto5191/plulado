# priority465 source path v276 (priority469)

Read-only source reference audit; priority465 unmodified. Column references in `priority465_manifest_csv_correspondence.py`:

- `expected_sha256`: line 43 (non-empty check), line 50 (compared with manifest value; this comparison alone decides match vs expected_mismatch).
- `actual_sha256`: line 43 only (non-empty check). Its value is never compared.
- `result`: line 43 only (non-empty check). Its value is never used as a judgement condition.

Synthetic cases in `priority469-source-path.csv`, 4 of 4 as recorded: actual_sha256 set to another valid 64-hex value is undetected (exit 0); expected mismatch with actual equal to the manifest value is detected only as expected_mismatch (exit 1); result set to a non-match string, and result set to expected_mismatch while expected matches the manifest, are both undetected (exit 0). Source references and execution results agree; no contradiction with v275 undetected results.

No priority465 change, no auto-repair, no judgement-logic change. A04 individual confirmation not completed; A06 limited pass maintained; A13 unresolved; formal adoption pending.
