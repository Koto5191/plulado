"""v203: ordered vertex-link edge to generating face correspondence."""
import csv
from collections import Counter, defaultdict

def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, fields):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

face_by_link_edge = {}
incident_faces = defaultdict(list)
face_vertices = {}
for r in read_csv("priority409-obj-face-records.csv"):
    face = int(r["obj_face"])
    vertices = list(map(int, r["vertex_indices"].split(";")))
    face_vertices[face] = vertices
    for vertex in vertices:
        incident_faces[vertex].append(face)
        others = tuple(sorted(v for v in vertices if v != vertex))
        key = (vertex, others)
        if key in face_by_link_edge:
            raise ValueError(f"duplicate link edge correspondence {key}")
        face_by_link_edge[key] = face

rows = []
for r in read_csv("priority409-vertex-link-order.csv"):
    vertex = int(r["vertex"])
    kind = r["link_kind"]
    ordered_vertices = list(map(int, r["ordered_vertices"].split(";")))
    ordered_edges = []
    if r["ordered_edges"]:
        for item in r["ordered_edges"].split(";"):
            a, b = map(int, item.split("-"))
            ordered_edges.append(tuple(sorted((a, b))))
    face_ids = [face_by_link_edge[(vertex, edge)] for edge in ordered_edges]
    adjacent_pairs = []
    pair_count = len(ordered_edges) if kind == "closed" else max(len(ordered_edges) - 1, 0)
    shared_ok = 0
    for i in range(pair_count):
        edge_a = ordered_edges[i]
        edge_b = ordered_edges[(i + 1) % len(ordered_edges)]
        shared = set(edge_a) & set(edge_b)
        face_a = face_ids[i]
        face_b = face_ids[(i + 1) % len(face_ids)]
        ok = len(shared) == 1 and all(
            vertex in face_vertices[f] and next(iter(shared)) in face_vertices[f]
            for f in (face_a, face_b))
        shared_ok += int(ok)
        adjacent_pairs.append(f"{face_a}-{face_b}:{next(iter(shared)) if shared else ''}")
    rows.append({
        "vertex": vertex,
        "link_kind": kind,
        "ordered_edges": r["ordered_edges"],
        "ordered_edge_count": len(ordered_edges),
        "face_ids": ";".join(map(str, face_ids)),
        "face_count": len(face_ids),
        "unique_face_count": len(set(face_ids)),
        "counts_match": int(len(ordered_edges) == len(face_ids)),
        "face_coverage_complete": int(Counter(face_ids) == Counter(incident_faces[vertex])),
        "adjacent_face_pairs": ";".join(adjacent_pairs),
        "adjacent_pair_count": pair_count,
        "adjacent_shared_vertex_ok": shared_ok,
    })

kind_distribution = Counter(r["link_kind"] for r in rows)
block_membership = read_csv("priority409-block-vertex-membership.csv")
block_edges = read_csv("priority409-block-edge-membership.csv")
summary = [
    {"metric": "vertices", "value": len(rows)},
    {"metric": "link_kind_distribution",
     "value": ";".join(f"{k}:{kind_distribution[k]}" for k in sorted(kind_distribution))},
    {"metric": "ordered_edge_records", "value": sum(r["ordered_edge_count"] for r in rows)},
    {"metric": "face_id_records", "value": sum(r["face_count"] for r in rows)},
    {"metric": "counts_match_vertices", "value": sum(r["counts_match"] for r in rows)},
    {"metric": "face_coverage_complete_vertices",
     "value": sum(r["face_coverage_complete"] for r in rows)},
    {"metric": "adjacent_face_pairs", "value": sum(r["adjacent_pair_count"] for r in rows)},
    {"metric": "adjacent_shared_vertex_ok", "value": sum(r["adjacent_shared_vertex_ok"] for r in rows)},
    {"metric": "blocks", "value": len({r["block_ids"] for r in block_edges})},
    {"metric": "articulations",
     "value": sum(1 for r in block_membership if int(r["block_count"]) >= 2)},
    {"metric": "block_pairs", "value": len(read_csv("priority409-block-pair-sharing.csv"))},
    {"metric": "edges", "value": len(block_edges)},
]

write_csv("priority409-vertex-link-faces.csv", rows,
          ["vertex", "link_kind", "ordered_edges", "ordered_edge_count",
           "face_ids", "face_count", "unique_face_count", "counts_match",
           "face_coverage_complete", "adjacent_face_pairs",
           "adjacent_pair_count", "adjacent_shared_vertex_ok"])
write_csv("priority409-vertex-link-faces-summary.csv", summary, ["metric", "value"])
print(f"vertices={len(rows)} face_records={sum(r['face_count'] for r in rows)} "
      f"coverage={sum(r['face_coverage_complete'] for r in rows)}")
