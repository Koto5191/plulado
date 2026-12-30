#!/usr/bin/env python3
"""Audit AUDIT_SUMMARY description consistency for v258-v268 (read-only).

For each version, extract from AUDIT_SUMMARY.md: heading version, OBJ name,
submitted/SHA counts in Submission identity, run.log reference version and
step-count wording in identity, Reproduction step-count wording and step
range. Compare with the same version's README (title version, submitted/SHA
counts, numbered command count) and run.log (header count). Past files are
only read. Reason for any stale description is recorded undetermined.
"""
import csv
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
VERSIONS = list(range(258, 269))

WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
    "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
    "seventy": 70, "eighty": 80, "ninety": 90,
}


def word_number(text):
    total = 0
    for part in text.split("-"):
        if part == "hundred":
            total = (total or 1) * 100
        elif part in WORDS:
            total += WORDS[part]
        else:
            return None
    return total


def folder(v):
    matches = sorted(BASE.glob(f"c1-grey-3d-v{v}-2026-*"))
    assert len(matches) == 1, (v, matches)
    return matches[0]


def main():
    rows = []
    for v in VERSIONS:
        d = folder(v)
        audit = (d / "AUDIT_SUMMARY.md").read_text()
        readme = (d / "README.md").read_text()
        runlog = (d / "run.log").read_text()

        heading = re.search(r"^# Audit summary v(\d+)", audit, re.M)
        obj = re.search(r"`(c1-grey-3d-v\d+\.obj)` is byte-identical", audit)
        counts = re.search(
            r"folder contains (\d+) submitted files\..*?other (\d+) files", audit, re.S)
        runref = re.search(
            r"`run\.log` is the actual v(\d+) execution record for the "
            r"([a-z-]+)-step procedure", audit)
        repro = re.search(
            r"Use only the ([a-z-]+)-step formal procedure.*?steps 1-(\d+)",
            audit, re.S)
        rtitle = re.search(r"^# C1 grey 3D v(\d+)", readme, re.M)
        rcounts = re.search(
            r"values for the other (\d+) submitted files.*?contains (\d+) files",
            readme, re.S)
        rcmds = re.findall(r"^\d+\. `python3 ", readme, re.M)
        headers = re.findall(r"^# (\d+) / (\d+)$", runlog, re.M)

        audit_sub = int(counts.group(1)) if counts else None
        audit_sha = int(counts.group(2)) if counts else None
        readme_sub = int(rcounts.group(2)) if rcounts else None
        readme_sha = int(rcounts.group(1)) if rcounts else None
        ident_steps = word_number(runref.group(2)) if runref else None
        repro_steps = word_number(repro.group(1)) if repro else None
        repro_range = int(repro.group(2)) if repro else None
        runlog_steps = len(headers)

        def add(item, summary_value, actual_value, basis):
            if summary_value is None or actual_value is None:
                verdict = "not_found"
            elif str(summary_value) == str(actual_value):
                verdict = "match"
            else:
                verdict = "mismatch"
            rows.append({
                "version": f"v{v}", "item": item,
                "summary_value": summary_value, "actual_value": actual_value,
                "verdict": verdict, "basis": basis,
                "reason": "undetermined" if verdict == "mismatch" else "",
            })

        add("heading_version", f"v{heading.group(1)}" if heading else None,
            f"v{v}", "AUDIT_SUMMARY first heading vs folder version")
        add("obj_name", obj.group(1) if obj else None,
            f"c1-grey-3d-v{v}.obj", "identity OBJ name vs folder version")
        add("submitted_files", audit_sub, readme_sub,
            "identity submitted count vs README submitted count")
        add("sha_targets", audit_sha, readme_sha,
            "identity SHA count vs README SHA count")
        add("runlog_reference_version",
            f"v{runref.group(1)}" if runref else None, f"v{v}",
            "identity run.log reference vs folder version")
        add("identity_step_wording", ident_steps, runlog_steps,
            "identity step-count wording vs run.log header count")
        add("reproduction_step_wording", repro_steps, runlog_steps,
            "Reproduction step-count wording vs run.log header count")
        add("reproduction_step_range", repro_range, runlog_steps,
            "Reproduction steps 1-N vs run.log header count")
        add("identity_vs_reproduction_steps", ident_steps, repro_steps,
            "identity step wording vs Reproduction step wording in same file")
        add("readme_title_version", f"v{rtitle.group(1)}" if rtitle else None,
            f"v{v}", "README title vs folder version")
        add("readme_command_count", len(rcmds), runlog_steps,
            "README numbered commands vs run.log header count")

    out = Path(__file__).resolve().parent / "priority462-audit-summary-consistency.csv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    mism = [r for r in rows if r["verdict"] == "mismatch"]
    print(f"versions={len(VERSIONS)} rows={len(rows)} mismatches={len(mism)}")
    for r in mism:
        print(r["version"], r["item"], r["summary_value"], "!=", r["actual_value"])


if __name__ == "__main__":
    main()
