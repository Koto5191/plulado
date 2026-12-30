#!/usr/bin/env python3
"""v273: anomaly-detection test of priority465 in isolated temp environments.
Builds synthetic sibling version folders (v258-v271) per case, copies the
unmodified priority465 script into a temp audit folder, runs it, and records
expected vs actual detection and exit code. Past real files are never written.
Exits nonzero if any case deviates from expectation."""
import csv, os, shutil, subprocess, sys, tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "priority466-anomaly-detection.csv")
SRC = os.path.join(HERE, "priority465_manifest_csv_correspondence.py")
H = {n: c * 64 for n, c in [("a.txt", "a"), ("b.txt", "b"), ("c.txt", "c")]}

def build(root, mutate):
    # manifests v258-v270: a.txt, b.txt each
    manifest_lines = {v: [f"{H['a.txt']}  a.txt", f"{H['b.txt']}  b.txt"] for v in range(258, 271)}
    records = [[v, n, H[n], H[n], "match"] for v in range(258, 271) for n in ("a.txt", "b.txt")]
    mutate(manifest_lines, records)
    for v in range(258, 271):
        d = os.path.join(root, f"c1-grey-3d-v{v}-test"); os.makedirs(d)
        open(os.path.join(d, "SHA256SUMS.txt"), "w").write("\n".join(manifest_lines[v]) + "\n")
    d271 = os.path.join(root, "c1-grey-3d-v271-test"); os.makedirs(d271)
    shutil.copy(os.path.join(HERE, "priority464_sha_value.py"), os.path.join(d271, "priority464_sha_value.py"))
    with open(os.path.join(d271, "priority464-sha-value.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["version", "file", "expected_sha256", "actual_sha256", "result"]); w.writerows(records)
    audit = os.path.join(root, "c1-grey-3d-v272-test"); os.makedirs(audit)
    shutil.copy(SRC, os.path.join(audit, "priority465_manifest_csv_correspondence.py"))
    return audit

CASES = [
    ("normal", lambda m, r: None, {}, 0),
    ("expected_mismatch", lambda m, r: r.__setitem__(0, [258, "a.txt", "f" * 64, "f" * 64, "match"]), {"expected_mismatch": 1}, 1),
    ("missing_in_csv", lambda m, r: r.pop(0), {"missing_in_csv": 1}, 1),
    ("extra_in_csv", lambda m, r: r.append([258, "c.txt", H["c.txt"], H["c.txt"], "match"]), {"extra_in_csv": 1}, 1),
    ("duplicate_in_manifest", lambda m, r: m[258].append(f"{H['a.txt']}  a.txt"), {"duplicate_in_manifest": 1}, 1),
    ("duplicate_in_csv", lambda m, r: r.append(list(r[0])), {"duplicate_in_csv": 1}, 1),
    ("empty_field", lambda m, r: r.__setitem__(0, [258, "a.txt", H["a.txt"], "", ""]), {"incomplete_record": 1}, 1),
    ("combined", lambda m, r: (r.pop(0), r.append([258, "c.txt", H["c.txt"], H["c.txt"], "match"]),
                                m[259].append(f"{H['a.txt']}  a.txt"), r.append(list(r[0]))),
     {"missing_in_csv": 1, "extra_in_csv": 1, "duplicate_in_manifest": 1, "duplicate_in_csv": 1}, 1),
]

def main():
    rows = []
    all_ok = True
    for name, mutate, expected, expected_exit in CASES:
        with tempfile.TemporaryDirectory() as root:
            audit = build(root, mutate)
            p = subprocess.run([sys.executable, "priority465_manifest_csv_correspondence.py"],
                               cwd=audit, capture_output=True, text=True)
            out_csv = os.path.join(audit, "priority465-manifest-csv-correspondence.csv")
            counts = Counter()
            if os.path.isfile(out_csv):
                with open(out_csv, newline="") as f:
                    for row in csv.DictReader(f):
                        if row["result"] != "match":
                            counts[row["result"]] += 1
            actual = dict(counts)
            ok = (actual == expected and p.returncode == expected_exit)
            all_ok = all_ok and ok
            rows.append([name, ";".join(f"{k}={v}" for k, v in sorted(expected.items())) or "none",
                         ";".join(f"{k}={v}" for k, v in sorted(actual.items())) or "none",
                         expected_exit, p.returncode, "pass" if ok else "fail"])
            print(f"{name}: expected={expected} actual={actual} exit={p.returncode} {'pass' if ok else 'FAIL'}")
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["case", "expected_detection", "actual_detection", "expected_exit", "actual_exit", "result"])
        w.writerows(rows)
    print(f"cases={len(rows)} pass={sum(1 for r in rows if r[5]=='pass')}")
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
