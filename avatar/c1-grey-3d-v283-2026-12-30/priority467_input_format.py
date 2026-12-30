#!/usr/bin/env python3
"""v274: input-format anomaly behaviour of unmodified priority465, isolated
synthetic temp environments. Records detection vs exception vs normal-treated
and exit code per case. Past files never written. Exits nonzero if observed
behaviour differs from the recorded expectation."""
import csv, os, shutil, subprocess, sys, tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "priority467-input-format.csv")
SRC = os.path.join(HERE, "priority465_manifest_csv_correspondence.py")
H = {n: c * 64 for n, c in [("a.txt", "a"), ("b.txt", "b")]}

def build(root, mutate):
    manifest = {v: [f"{H['a.txt']}  a.txt", f"{H['b.txt']}  b.txt"] for v in range(258, 271)}
    header = ["version", "file", "expected_sha256", "actual_sha256", "result"]
    records = [[v, n, H[n], H[n], "match"] for v in range(258, 271) for n in ("a.txt", "b.txt")]
    mutate(manifest, header, records)
    for v in range(258, 271):
        d = os.path.join(root, f"c1-grey-3d-v{v}-test"); os.makedirs(d)
        open(os.path.join(d, "SHA256SUMS.txt"), "w").write("\n".join(manifest[v]) + "\n")
    d271 = os.path.join(root, "c1-grey-3d-v271-test"); os.makedirs(d271)
    shutil.copy(os.path.join(HERE, "priority464_sha_value.py"), os.path.join(d271, "priority464_sha_value.py"))
    with open(os.path.join(d271, "priority464-sha-value.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(records)
    audit = os.path.join(root, "c1-grey-3d-v272-test"); os.makedirs(audit)
    shutil.copy(SRC, os.path.join(audit, "priority465_manifest_csv_correspondence.py"))
    return audit

def setrec(i, idx, val):
    def m(manifest, header, records): records[i][idx] = val
    return m

CASES = [
    ("expected_empty_only", setrec(0, 2, ""), "detected:expected_mismatch=1;incomplete_record=1", 1),
    ("actual_empty_only", setrec(0, 3, ""), "detected:incomplete_record=1", 1),
    ("result_empty_only", setrec(0, 4, ""), "detected:incomplete_record=1", 1),
    ("sha_wrong_length_csv", setrec(0, 2, "abc"), "detected:expected_mismatch=1", 1),
    ("sha_non_hex_csv", setrec(0, 2, "g" * 64), "detected:expected_mismatch=1", 1),
    ("sha_wrong_length_manifest", lambda m, h, r: m[258].__setitem__(0, "abc  a.txt"), "exception:AssertionError", 1),
    ("manifest_malformed_line", lambda m, h, r: m[258].append("garbage"), "exception:AssertionError", 1),
    ("csv_missing_column", lambda m, h, r: (h.remove("result"), [row.pop(4) for row in r]), "exception:KeyError", 1),
    ("version_non_numeric", setrec(0, 0, "x"), "exception:ValueError", 1),
]

def main():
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
                exc = p.stderr.strip().splitlines()[-1].split(":")[0].strip()
                actual = f"exception:{exc}"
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
