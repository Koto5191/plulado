#!/usr/bin/env python3
"""Independent correspondence check for cluster geometry summary."""

import csv
import sys
from collections import Counter, defaultdict


def main():
    with open("segment-overlap-cause.csv", newline="", encoding="utf-8") as handle:
        cause_rows = [
            row for row in csv.DictReader(handle) if row["category"] != "ordinary_shared_edge"
        ]

    grouped = defaultdict(list)
    for row in cause_rows:
        grouped[int(row["cluster_id"])].append(row)

    expected = {}
    for cluster_id, rows in grouped.items():
        face_ids = {int(row["face1"]) for row in rows} | {int(row["face2"]) for row in rows}
        categories = Counter(row["category"] for row in rows)
        component_pairs = Counter(row["component_pair"] for row in rows)
        expected[cluster_id] = (
            len(rows),
            len(face_ids),
            ";".join(f"{name}:{count}" for name, count in sorted(categories.items())),
            ";".join(f"{name}:{count}" for name, count in sorted(component_pairs.items())),
        )

    actual = {}
    duplicates = 0
    bbox_errors = 0
    with open("cluster-geometry.csv", newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            cluster_id = int(row["cluster_id"])
            if cluster_id in actual:
                duplicates += 1
            actual[cluster_id] = (
                int(row["pairs"]),
                int(row["faces"]),
                row["categories"],
                row["component_pairs"],
            )
            for axis in ("x", "y", "z"):
                minimum = float(row[f"bbox_min_{axis}"])
                maximum = float(row[f"bbox_max_{axis}"])
                center = float(row[f"center_{axis}"])
                if not (minimum <= center <= maximum):
                    bbox_errors += 1

    missing = set(expected) - set(actual)
    extra = set(actual) - set(expected)
    mismatches = {
        cluster_id
        for cluster_id in set(expected) & set(actual)
        if expected[cluster_id] != actual[cluster_id]
    }
    print("independent_clusters", len(expected))
    print("independent_nonordinary_pairs", len(cause_rows))
    print("missing", len(missing), "extra", len(extra), "mismatches", len(mismatches))
    print("duplicate_rows", duplicates, "bbox_errors", bbox_errors)
    failed = bool(missing or extra or mismatches or duplicates or bbox_errors)
    print("FAIL" if failed else "MATCH")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
