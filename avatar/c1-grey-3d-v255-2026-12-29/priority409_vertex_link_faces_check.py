"""Independent v203 link-face correspondence check from OBJ."""
import csv
import sys
from collections import Counter, defaultdict

def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

checked = {int(r["obj_face"]) for r in read_csv("priority409-obj-face-records.csv")}
faces = {}
with open("c1-grey-3d-v255.obj") as f:
    index = 0
    for line in f:
        if line.startswith("f "):
            if index in checked:
                faces[index] = [int(token.split("/")[0]) for token in line.split()[1:]]
            index += 1
if set(faces) != checked:
    raise ValueError("checked faces not reconstructed from OBJ")

edges_by_vertex = defaultdict(list)
face_by_link_edge = {}
incident_faces = defaultdict(list)
for face, vertices in faces.items():
    for i, vertex in enumerate(vertices):
        incident_faces[vertex].append(face)
        others = tuple(sorted((vertices[(i + 1) % 3], vertices[(i + 2) % 3])))
        edges_by_vertex[vertex].append(others)
        face_by_link_edge[(vertex, others)] = face

rows = []
for vertex in sorted(edges_by_vertex):
    link_edges = edges_by_vertex[vertex]
    link_vertices = sorted({v for edge in link_edges for v in edge})
    successor = defaultdict(list)
    degree = Counter()
    for a, b in link_edges:
        successor[a].append(b)
        successor[b].append(a)
        degree[a] += 1
        degree[b] += 1
    for v in successor:
        successor[v].sort(reverse=True)
    kind = "closed" if len(link_edges) - len(link_vertices) + 1 > 0 else "open"
    endpoints = sorted(v for v in link_vertices if degree[v] == 1)
    start = endpoints[0] if kind == "open" else min(link_vertices)
    ordered_edges = []
    previous = None
    current = start
    while len(ordered_edges) < len(link_edges):
        choices = [v for v in successor[current] if v != previous]
        if not choices:
            break
        nxt = choices[-1]
        ordered_edges.append(tuple(sorted((current, nxt))))
        previous, current = current, nxt
    face_ids = [face_by_link_edge[(vertex, edge)] for edge in ordered_edges]
    pair_count = len(ordered_edges) if kind == "closed" else max(len(ordered_edges) - 1, 0)
    adjacent_pairs = []
    shared_ok = 0
    for i in range(pair_count):
        edge_a = ordered_edges[i]
        edge_b = ordered_edges[(i + 1) % len(ordered_edges)]
        shared = set(edge_a) & set(edge_b)
        face_a = face_ids[i]
        face_b = face_ids[(i + 1) % len(face_ids)]
        ok = len(shared) == 1 and all(
            vertex in faces[f] and next(iter(shared)) in faces[f]
            for f in (face_a, face_b))
        shared_ok += int(ok)
        adjacent_pairs.append(f"{face_a}-{face_b}:{next(iter(shared)) if shared else ''}")
    rows.append({
        "vertex": str(vertex),
        "link_kind": kind,
        "ordered_edges": ";".join(f"{a}-{b}" for a, b in ordered_edges),
        "ordered_edge_count": str(len(ordered_edges)),
        "face_ids": ";".join(map(str, face_ids)),
        "face_count": str(len(face_ids)),
        "unique_face_count": str(len(set(face_ids))),
        "counts_match": str(int(len(ordered_edges) == len(face_ids))),
        "face_coverage_complete": str(int(Counter(face_ids) == Counter(incident_faces[vertex]))),
        "adjacent_face_pairs": ";".join(adjacent_pairs),
        "adjacent_pair_count": str(pair_count),
        "adjacent_shared_vertex_ok": str(shared_ok),
    })

kind_distribution = Counter(r["link_kind"] for r in rows)
block_membership = read_csv("priority409-block-vertex-membership.csv")
block_edges = read_csv("priority409-block-edge-membership.csv")
summary = [
    {"metric": "vertices", "value": str(len(rows))},
    {"metric": "link_kind_distribution",
     "value": ";".join(f"{k}:{kind_distribution[k]}" for k in sorted(kind_distribution))},
    {"metric": "ordered_edge_records",
     "value": str(sum(int(r["ordered_edge_count"]) for r in rows))},
    {"metric": "face_id_records", "value": str(sum(int(r["face_count"]) for r in rows))},
    {"metric": "counts_match_vertices",
     "value": str(sum(int(r["counts_match"]) for r in rows))},
    {"metric": "face_coverage_complete_vertices",
     "value": str(sum(int(r["face_coverage_complete"]) for r in rows))},
    {"metric": "adjacent_face_pairs",
     "value": str(sum(int(r["adjacent_pair_count"]) for r in rows))},
    {"metric": "adjacent_shared_vertex_ok",
     "value": str(sum(int(r["adjacent_shared_vertex_ok"]) for r in rows))},
    {"metric": "blocks", "value": str(len({r["block_ids"] for r in block_edges}))},
    {"metric": "articulations",
     "value": str(sum(1 for r in block_membership if int(r["block_count"]) >= 2))},
    {"metric": "block_pairs", "value": str(len(read_csv("priority409-block-pair-sharing.csv")))},
    {"metric": "edges", "value": str(len(block_edges))},
]

def compare(path, expected, fields):
    actual = read_csv(path)
    expected_keys = [tuple(r[field] for field in fields) for r in expected]
    actual_keys = [tuple(r[field] for field in fields) for r in actual]
    missing = sum((Counter(expected_keys) - Counter(actual_keys)).values())
    extra = sum((Counter(actual_keys) - Counter(expected_keys)).values())
    mismatches = sum(1 for a, b in zip(actual_keys, expected_keys) if a != b)
    mismatches += abs(len(actual_keys) - len(expected_keys))
    duplicates = len(actual_keys) - len(set(actual_keys))
    print(f"{path}: missing={missing} extra={extra} "
          f"mismatches={mismatches} duplicates={duplicates}")
    return missing == extra == mismatches == duplicates == 0

fields = ["vertex", "link_kind", "ordered_edges", "ordered_edge_count",
          "face_ids", "face_count", "unique_face_count", "counts_match",
          "face_coverage_complete", "adjacent_face_pairs",
          "adjacent_pair_count", "adjacent_shared_vertex_ok"]
ok = True
ok &= compare("priority409-vertex-link-faces.csv", rows, fields)
ok &= compare("priority409-vertex-link-faces-summary.csv", summary, ["metric", "value"])
print("MATCH" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
