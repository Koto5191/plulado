#!/usr/bin/env python3
"""Independent length/direction check using exact convex clipping."""

import csv
import math
import sys

import cluster_geometry_check as clipping


def format_component(value):
    text = f"{value:.9f}"
    return "0.000000000" if text == "-0.000000000" else text


def canonical_direction(delta, length):
    direction = [float(value) / length for value in delta]
    for value in direction:
        if abs(value) > 1e-12:
            if value < 0:
                direction = [-component for component in direction]
            break
    return direction


def main():
    vertices, faces = clipping.load_obj_independently()
    hulls = [clipping.hull(face, vertices) for face in faces]
    with open("segment-overlap-cause.csv", newline="", encoding="utf-8") as handle:
        cause_rows = [
            row for row in csv.DictReader(handle) if row["category"] != "ordinary_shared_edge"
        ]

    expected = {}
    for row in cause_rows:
        points = clipping.clipped_intersection_points(
            hulls[int(row["face1"])], hulls[int(row["face2"])]
        )
        if len(points) != 2:
            print("endpoint_count_error", row["face1"], row["face2"], len(points))
            return 1
        delta = tuple(points[1][axis] - points[0][axis] for axis in range(3))
        squared_length = sum(value * value for value in delta)
        length = math.sqrt(float(squared_length))
        direction = canonical_direction(delta, length)
        expected[(int(row["face1"]), int(row["face2"]))] = (
            f"{float(squared_length):.12g}",
            f"{length:.9f}",
            format_component(direction[0]),
            format_component(direction[1]),
            format_component(direction[2]),
        )

    actual = {}
    duplicates = 0
    with open("segment-length-direction.csv", newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = (int(row["face1"]), int(row["face2"]))
            if key in actual:
                duplicates += 1
            actual[key] = (
                row["squared_length"],
                row["length"],
                row["direction_x"],
                row["direction_y"],
                row["direction_z"],
            )

    missing = set(expected) - set(actual)
    extra = set(actual) - set(expected)
    mismatches = {
        key for key in set(expected) & set(actual) if expected[key] != actual[key]
    }
    print("independent_segments", len(expected))
    print("missing", len(missing), "extra", len(extra), "mismatches", len(mismatches))
    print("duplicate_rows", duplicates)
    failed = bool(missing or extra or mismatches or duplicates)
    print("FAIL" if failed else "MATCH")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
