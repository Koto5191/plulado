#!/usr/bin/env python3
"""v291: recompute SHA256 of all 622 v291 manifest targets from actual bytes
in the sibling v291 folder (read-only). Records per-file result; exits nonzero
on any mismatch/missing/unreadable/malformed."""
import csv, hashlib, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "c1-grey-3d-v291-2026-12-30")
OUT = os.path.join(HERE, "priority485-v291-sha-recompute.csv")
LINE = re.compile(r"^([0-9a-f]{64}) {1,2}(.+)$")

def main():
    rows, counts = [], Counter()
    with open(os.path.join(SRC, "SHA256SUMS.txt"), encoding="utf-8") as f:
        lines = [l.rstrip("\n") for l in f if l.strip()]
    for line in lines:
        m = LINE.match(line)
        if not m:
            rows.append(["", "", "", "malformed"]); counts["malformed"] += 1; continue
        expected, name = m.group(1), m.group(2)
        path = os.path.join(SRC, name)
        if not os.path.isfile(path):
            rows.append([name, expected, "", "missing"]); counts["missing"] += 1; continue
        try:
            h = hashlib.sha256()
            with open(path, "rb") as fh:
                for chunk in iter(lambda: fh.read(1024 * 1024), b""):
                    h.update(chunk)
            actual = h.hexdigest()
        except OSError:
            rows.append([name, expected, "", "unreadable"]); counts["unreadable"] += 1; continue
        result = "match" if actual == expected else "mismatch"
        counts[result] += 1
        rows.append([name, expected, actual, result])
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["file", "manifest_sha256", "recomputed_sha256", "result"])
        w.writerows(rows)
    total = len(rows)
    print(f"total={total} match={counts['match']} mismatch={counts['mismatch']} "
          f"missing={counts['missing']} unreadable={counts['unreadable']} malformed={counts['malformed']}")
    ok = total == 622 and counts["match"] == 622
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
