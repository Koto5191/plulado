# priority465 input-format behaviour v274 (priority467)

Isolated synthetic temp environments, unmodified priority465 copied and run per case; expected vs actual behaviour and exit code in `priority467-input-format.csv`. 9 cases, all as recorded.

Detected (exit 1, normal anomaly reporting): expected_sha256 empty only (incomplete_record plus expected_mismatch, since empty differs from manifest); actual_sha256 empty only (incomplete_record); result empty only (incomplete_record); CSV expected SHA wrong length and non-hex (each expected_mismatch — detected as mismatch, format itself is not separately validated).

Exception termination (exit 1, traceback, not normal anomaly reporting): manifest SHA wrong length (AssertionError from manifest line pattern); manifest malformed line (AssertionError); CSV missing required column (KeyError); version non-numeric (ValueError). These stop the audit rather than producing a detection row; they are not treated as normal, but also not reported through the anomaly categories.

No case was treated as normal (exit 0). Limits: synthetic small data; behaviour categories only. A04 individual confirmation not completed; A06 limited pass maintained; A13 unresolved; formal adoption pending.
