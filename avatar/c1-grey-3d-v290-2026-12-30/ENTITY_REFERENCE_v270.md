# Entity-reference consistency audit v270

Scope: v258-v269. `priority463_entity_reference.py` reads each version's
sibling folder (read-only) and records 9 items per version in
`priority463-entity-reference.csv` (108 rows): documented OBJ name vs actual
`.obj` file present; README and AUDIT_SUMMARY submitted counts vs actual
folder file count; README and AUDIT_SUMMARY SHA target counts vs
`SHA256SUMS.txt` line count; SHA256SUMS malformed lines, duplicate target
names, targets missing from the folder, and folder files neither
`SHA256SUMS.txt` itself nor listed. This folder alone does not contain the
past versions' files; sibling folders are read. Hash values themselves are
not recomputed in this audit.

## Findings

- All 108 rows match; no mismatch and no not_found in v258-v269.
- Each version's documented OBJ name is the single `.obj` file present.
- Submitted counts equal actual folder file counts, and SHA target counts
  equal manifest line counts, in both README and AUDIT_SUMMARY.
- No malformed SHA256SUMS line, duplicate target, missing target, or
  unlisted folder file in any of the 12 versions. The counted scope
  (all regular files in the folder, manifest excluding itself) is the
  same for every version.

## Unchanged judgments

A04 individual confirmation remains not completed; A06 limited pass
(seven-pair record correspondence) is maintained; A13 label disagreement
remains unresolved; formal adoption remains pending. No README/AUDIT_SUMMARY
correction, no SHA256SUMS regeneration, no specification, shape, classifier,
checker, extractor, or past-file change.
