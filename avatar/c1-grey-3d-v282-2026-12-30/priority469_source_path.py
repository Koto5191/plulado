#!/usr/bin/env python3
"""v276: read-only source-path audit of priority465 column usage plus four
isolated synthetic cases. priority465 unmodified; past files never written.
Exits nonzero if observed behaviour differs from recorded expectation."""
import csv, os, re, shutil, subprocess, sys, tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "priority469-source-path.csv")
SRC = os.path.join(HERE, "priority465_manifest_csv_correspondence.py")
H = {n: c * 64 for n, c in [("a.txt", "a"), ("b.txt", "b")]}

def source_refs():
    lines = open(SRC, encoding="utf-8").read().splitlines()
    refs = []
    for col in ("expected_sha256", "actual_sha256", "result"):
        hits = [i + 1 for i, l in enumerate(lines) if f'row["{col}"]' in l or f'records[key]["{col}"]' in l]
        refs.append((col, hits))
    return refs

def build(root, mutate):
    manifest = {v: [f"{H['a.txt']}  a.txt", f"{H['b.txt']}  b.txt"] for v in range(258, 271)}
    records = [[v, n, H[n], H[n], "match"] for v in range(258, 271) for n in ("a.txt", "b.txt")]
    mutate(records)
    for v in range(258, 271):
        d = os.path.join(root, f"c1-grey-3d-v{v}-test"); os.makedirs(d)
        open(os.path.join(d, "SHA256SUMS.txt"), "w").write("\n".join(manifest[v]) + "\n")
    d271 = os.path.join(root, "c1-grey-3d-v271-test"); os.makedirs(d271)
    shutil.copy(os.path.join(HERE, "priority464_sha_value.py"), os.path.join(d271, "priority464_sha_value.py"))
    with open(os.path.join(d271, "priority464-sha-value.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["version", "file", "expected_sha256", "actual_sha256", "result"]); w.writerows(records)
    audit = os.path.join(root, "c1-grey-3d-v272-test"); os.makedirs(audit)
    shutil.copy(SRC, os.path.join(audit, "priority465_manifest_csv_correspondence.py"))
    return audit

def setrec(idx, val):
    def m(records): records[0][idx] = val
    return m

def both(exp, act):
    def m(records): records[0][2] = exp; records[0][3] = act
    return m

CASES = [
    ("actual_other_valid_sha", setrec(3, "c" * 64), "undetected_normal", 0),
    ("actual_valid_expected_mismatch", both("b" * 64, "a" * 64), "detected:expected_mismatch=1", 1),
    ("result_non_match_string", setrec(4, "mismatch"), "undetected_normal", 0),
    ("result_expected_mismatch_but_expected_ok", setrec(4, "expected_mismatch"), "undetected_normal", 0),
]

def main():
    refs = source_refs()
    for col, hits in refs:
        print(f"source_ref {col}: lines {','.join(map(str, hits))}")
    rows, all_ok = [], True
    for name, mutate, expected, expected_exit in CASES:
        with tempfile.TemporaryDirectory() as root:
            audit = build(root, mutate)
            p = subprocess.run([sys.executable, "priority465_manifest_csv_correspondence.py"],
                               cwd=audit, capture_output=True, text=True)
            counts = Counter()
            out_csv = os.path.join(audit, "priority465-manifest-csv-correspondence.csv")
            if os.path.isfile(out_csv):
                with open(out_csv, newline="") as f:
                    for row in csv.DictReader(f):
                        if row["result"] != "match": counts[row["result"]] += 1
            if "Traceback" in p.stderr:
                actual = "exception:" + p.stderr.strip().splitlines()[-1].split(":")[0].strip()
            elif counts:
                actual = "detected:" + ";".join(f"{k}={v}" for k, v in sorted(counts.items()))
            else:
                actual = "undetected_normal"
            ok = (actual == expected and p.returncode == expected_exit)
            all_ok = all_ok and ok
            rows.append([name, expected, actual, expected_exit, p.returncode, "pass" if ok else "fail"])
            print(f"{name}: expected={expected} actual={actual} exit={p.returncode} {'pass' if ok else 'FAIL'}")
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["case", "expected_behaviour", "actual_behaviour", "expected_exit", "actual_exit", "result"])
        w.writerows(rows)
    print(f"cases={len(rows)} pass={sum(1 for r in rows if r[5]=='pass')}")
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
