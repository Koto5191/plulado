# AUDIT_SUMMARY description consistency audit v269

Scope: v258-v268. For each version, `priority462_audit_summary_consistency.py`
reads that version's `AUDIT_SUMMARY.md`, `README.md`, and `run.log` (past files
read-only) and records 11 items per version in
`priority462-audit-summary-consistency.csv` (121 rows): heading version, OBJ
name, submitted/SHA counts, run.log reference version, identity step-count
wording, Reproduction step-count wording and range, identity-vs-Reproduction
step wording, README title version, and README command count, each compared
with the same version's actual value. This folder alone does not contain the
past versions' files; sibling folders are read.

## Findings

- 26 mismatches, all in v260-v268. v258 and v259 have no mismatches.
- Heading version: `Audit summary v259` in every version v260-v268.
- run.log reference version: `actual v259 execution record` in v260-v268.
- Identity step-count wording: matches run.log through v264 (184), then stays
  at 184 in v265-v268 while run.log grows to 185-188; identity and
  Reproduction step wordings therefore differ inside the same file in
  v265-v268.
- OBJ name, submitted/SHA counts, Reproduction step wording and range, README
  title version, and README command count match in all 11 versions.
- Whether the stale heading/reference/wording is intentional history or an
  update omission cannot be determined from the files; recorded undetermined.
  No description was corrected, deleted, or unified.

## Unchanged judgments

A04 individual confirmation remains not completed; A06 limited pass (seven-pair
record correspondence) is maintained; A13 label disagreement remains
unresolved; formal adoption remains pending. No specification, shape,
classifier, checker, extractor, or existing-record change.
