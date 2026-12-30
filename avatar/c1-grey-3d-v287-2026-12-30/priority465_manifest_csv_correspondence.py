#!/usr/bin/env python3
"""v272: 1-to-1 correspondence between v258-v270 SHA256SUMS.txt manifests and
priority464-sha-value.csv records, keyed by (version, file). Duplicates, missing
rows and extra rows recorded separately. Also records priority464 exit-code
behaviour from its source. Past files read-only. This script exits nonzero if
any correspondence problem is found, so its exit code reflects its result."""
import csv, glob, os, re, sys
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "priority465-manifest-csv-correspondence.csv")
PAT = re.compile(r"^([0-9a-f]{64})  (.+)$")

def find(v):
    hits = sorted(glob.glob(os.path.join(BASE, f"c1-grey-3d-v{v}-*")))
    assert len(hits) == 1, (v, hits)
    return hits[0]

def main():
    manifest = {}   # (version,file) -> expected
    manifest_dup = []
    for v in range(258, 271):
        d = find(v)
        lines = [l for l in open(os.path.join(d, "SHA256SUMS.txt"), encoding="utf-8").read().splitlines() if l.strip()]
        for line in lines:
            m = PAT.match(line)
            assert m, (v, line)
            key = (v, m.group(2))
            if key in manifest:
                manifest_dup.append(key)
            manifest[key] = m.group(1)
    csv_path = os.path.join(find(271), "priority464-sha-value.csv")
    records = {}
    csv_dup = []
    incomplete = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            key = (int(row["version"]), row["file"])
            if key in records:
                csv_dup.append(key)
            records[key] = row
            if not row["expected_sha256"] or not row["actual_sha256"] or not row["result"]:
                incomplete.append(key)
    rows = []
    for key in sorted(set(manifest) | set(records)):
        v, name = key
        in_m, in_c = key in manifest, key in records
        if in_m and in_c:
            exp_ok = manifest[key] == records[key]["expected_sha256"]
            result = "match" if exp_ok else "expected_mismatch"
        elif in_m:
            result = "missing_in_csv"
        else:
            result = "extra_in_csv"
        rows.append([v, name, int(in_m), int(in_c), result])
    for key in manifest_dup:
        rows.append([key[0], key[1], 1, int(key in records), "duplicate_in_manifest"])
    for key in csv_dup:
        rows.append([key[0], key[1], int(key in manifest), 1, "duplicate_in_csv"])
    for key in incomplete:
        rows.append([key[0], key[1], int(key in manifest), 1, "incomplete_record"])
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["version", "file", "in_manifest", "in_csv", "result"])
        w.writerows(rows)
    c = Counter(r[4] for r in rows)
    print(f"manifest={len(manifest)} csv_records={len(records)} rows={len(rows)} " +
          " ".join(f"{k}={c.get(k,0)}" for k in ["match","expected_mismatch","missing_in_csv","extra_in_csv","duplicate_in_manifest","duplicate_in_csv","incomplete_record"]))
    for v in range(258, 271):
        print(f"v{v} manifest={sum(1 for k in manifest if k[0]==v)} csv={sum(1 for k in records if k[0]==v)}")
    # priority464 exit-code behaviour, from source
    src = open(os.path.join(find(271), "priority464_sha_value.py"), encoding="utf-8").read()
    unconditional = "return 0" in src and "return 1" not in src
    print(f"priority464_unconditional_return_0={int(unconditional)}")
    problems = sum(c.get(k, 0) for k in ["expected_mismatch","missing_in_csv","extra_in_csv","duplicate_in_manifest","duplicate_in_csv","incomplete_record"])
    print(f"problems={problems}")
    return 0 if problems == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
