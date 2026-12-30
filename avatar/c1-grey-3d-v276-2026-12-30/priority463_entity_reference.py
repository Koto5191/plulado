#!/usr/bin/env python3
"""Entity-reference consistency audit for v258-v269 (read-only).

For each version compare documented values with the actual sibling folder:
OBJ name documented in AUDIT_SUMMARY vs actual .obj file present; submitted
file count in README and AUDIT_SUMMARY vs actual folder file count; SHA
target count in README and AUDIT_SUMMARY vs SHA256SUMS.txt line count;
SHA256SUMS line format, duplicate names, missing target files, and files
present but not listed (excluding SHA256SUMS.txt itself). Past files are
only read; nothing is regenerated or corrected.
"""
import csv
import re
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
VERSIONS = list(range(258, 270))


def folder(v):
    matches = sorted(BASE.glob(f"c1-grey-3d-v{v}-2026-*"))
    assert len(matches) == 1, (v, matches)
    return matches[0]


def main():
    rows = []
    for v in VERSIONS:
        d = folder(v)
        files = sorted(p.name for p in d.iterdir() if p.is_file())
        audit = (d / "AUDIT_SUMMARY.md").read_text()
        readme = (d / "README.md").read_text()
        sha_lines = (d / "SHA256SUMS.txt").read_text().splitlines()

        obj_doc = re.search(r"`(c1-grey-3d-v\d+\.obj)` is byte-identical", audit)
        obj_actual = [f for f in files if f.endswith(".obj")]
        a_counts = re.search(
            r"folder contains (\d+) submitted files\..*?other (\d+) files",
            audit, re.S)
        r_counts = re.search(
            r"values for the other (\d+) submitted files.*?contains (\d+) files",
            readme, re.S)

        sha_names = []
        malformed = 0
        for line in sha_lines:
            m = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
            if m:
                sha_names.append(m.group(2))
            else:
                malformed += 1
        dup = [n for n, c in Counter(sha_names).items() if c > 1]
        missing = [n for n in sha_names if n not in files]
        unlisted = [f for f in files
                    if f != "SHA256SUMS.txt" and f not in sha_names]

        def add(item, documented, actual, basis):
            if documented is None or actual is None:
                verdict = "not_found"
            elif str(documented) == str(actual):
                verdict = "match"
            else:
                verdict = "mismatch"
            rows.append({
                "version": f"v{v}", "item": item,
                "documented_value": documented, "actual_value": actual,
                "verdict": verdict, "basis": basis,
            })

        add("obj_name_exists", obj_doc.group(1) if obj_doc else None,
            obj_actual[0] if len(obj_actual) == 1 else ";".join(obj_actual),
            "AUDIT_SUMMARY OBJ name vs actual .obj file in folder")
        add("readme_submitted_vs_folder",
            int(r_counts.group(2)) if r_counts else None, len(files),
            "README submitted count vs actual folder file count")
        add("audit_submitted_vs_folder",
            int(a_counts.group(1)) if a_counts else None, len(files),
            "AUDIT_SUMMARY submitted count vs actual folder file count")
        add("readme_sha_vs_manifest",
            int(r_counts.group(1)) if r_counts else None, len(sha_lines),
            "README SHA target count vs SHA256SUMS line count")
        add("audit_sha_vs_manifest",
            int(a_counts.group(2)) if a_counts else None, len(sha_lines),
            "AUDIT_SUMMARY SHA target count vs SHA256SUMS line count")
        add("sha_malformed_lines", 0, malformed,
            "SHA256SUMS lines not matching '<64 hex>  <name>'")
        add("sha_duplicate_names", 0, len(dup),
            "duplicate target names in SHA256SUMS: " + ";".join(dup))
        add("sha_missing_targets", 0, len(missing),
            "SHA256SUMS targets absent from folder: " + ";".join(missing))
        add("folder_unlisted_files", 0, len(unlisted),
            "folder files neither SHA256SUMS.txt nor listed: "
            + ";".join(unlisted))

    out = Path(__file__).resolve().parent / "priority463-entity-reference.csv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    mism = [r for r in rows if r["verdict"] != "match"]
    print(f"versions={len(VERSIONS)} rows={len(rows)} non_match={len(mism)}")
    for r in mism:
        print(r["version"], r["item"], r["documented_value"],
              r["verdict"], r["actual_value"])


if __name__ == "__main__":
    main()
