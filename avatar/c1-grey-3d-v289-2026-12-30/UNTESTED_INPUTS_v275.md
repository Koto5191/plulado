# priority465 untested inputs v275 (priority468)

Isolated synthetic temp environments, unmodified priority465; behaviour in `priority468-untested-inputs.csv`. 6 cases, all as recorded.

Undetected, treated as normal (exit 0): actual_sha256 wrong length, actual_sha256 non-hex, actual_sha256 uppercase hex, and result set to an unexpected non-empty string. priority465 only checks these fields are non-empty; it does not validate actual_sha256 format/value or result vocabulary.

Detected (exit 1): expected_sha256 uppercase hex, as expected_mismatch against the lowercase manifest value.

Exception termination (exit 1): manifest SHA uppercase hex, AssertionError from the lowercase-only manifest line pattern; not a normal detection report.

These are recorded behaviours, not fixes. No priority465 change, no auto-repair. A04 individual confirmation not completed; A06 limited pass maintained; A13 unresolved; formal adoption pending.
