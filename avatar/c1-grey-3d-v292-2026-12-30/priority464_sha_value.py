#!/usr/bin/env python3
"""v271: SHA256 value recomputation audit v258-v270. Past files read-only; no SHA regeneration, no repair."""
import csv, glob, hashlib, os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "priority464-sha-value.csv")
PAT = re.compile(r"^([0-9a-f]{64})  (.+)$")

def find(v):
    hits = sorted(glob.glob(os.path.join(BASE, f"c1-grey-3d-v{v}-*")))
    assert len(hits) == 1, (v, hits)
    return hits[0]

def main():
    rows = []
    for v in range(258, 271):
        d = find(v)
        manifest = os.path.join(d, "SHA256SUMS.txt")
        lines = [l for l in open(manifest, encoding="utf-8").read().splitlines() if l.strip()]
        for line in lines:
            m = PAT.match(line)
            if not m:
                rows.append([v, "", "", "", "malformed"])
                continue
            expected, name = m.group(1), m.group(2)
            path = os.path.join(d, name)
            if not os.path.isfile(path):
                rows.append([v, name, expected, "", "missing"])
                continue
            try:
                h = hashlib.sha256()
                with open(path, "rb") as f:
                    for chunk in iter(lambda: f.read(1 << 20), b""):
                        h.update(chunk)
                actual = h.hexdigest()
            except OSError:
                rows.append([v, name, expected, "", "unreadable"])
                continue
            rows.append([v, name, expected, actual, "match" if actual == expected else "mismatch"])
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["version", "file", "expected_sha256", "actual_sha256", "result"])
        w.writerows(rows)
    from collections import Counter
    c = Counter(r[4] for r in rows)
    print(f"total={len(rows)} " + " ".join(f"{k}={c.get(k,0)}" for k in ["match","mismatch","missing","unreadable","malformed"]))
    for v in range(258, 271):
        vr = [r for r in rows if r[0] == v]
        print(f"v{v} entries={len(vr)} match={sum(1 for r in vr if r[4]=='match')}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
