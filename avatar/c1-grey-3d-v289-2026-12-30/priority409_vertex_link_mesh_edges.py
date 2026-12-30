"""v205: ordered link vertices to original mesh edges."""
import csv
from collections import Counter, defaultdict

def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, fields):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader(); writer.writerows(rows)

face_vertices = {}
for r in read_csv("priority409-obj-face-records.csv"):
    face_vertices[int(r["obj_face"])] = list(map(int, r["vertex_indices"].split(";")))

rows = []
for r in read_csv("priority409-vertex-link-faces.csv"):
    center = int(r["vertex"]); kind = r["link_kind"]
    ordered_edges = [tuple(map(int, item.split("-"))) for item in r["ordered_edges"].split(";") if item]
    face_ids = list(map(int, r["face_ids"].split(";"))) if r["face_ids"] else []
    degree = Counter()
    for a, b in ordered_edges:
        degree[a] += 1; degree[b] += 1
    # Ordered link vertices from link-order file order reconstruction
    link_vertices = []
    for a, b in ordered_edges:
        for v in (a, b):
            if v not in link_vertices:
                link_vertices.append(v)
    # Use canonical order: endpoints/internal by traversal already encoded in edges;
    # sort only for correspondence listing stability is avoided: keep traversal order
    mesh_edges = [tuple(sorted((center, v))) for v in link_vertices]
    adjacent = []
    pair_count = len(face_ids) if kind == "closed" else max(len(face_ids) - 1, 0)
    shared_ok = 0
    for i in range(pair_count):
        fa = face_ids[i]; fb = face_ids[(i + 1) % len(face_ids)]
        shared_vertices = sorted(set(face_vertices[fa]) & set(face_vertices[fb]))
        link_shared = sorted(set(ordered_edges[i]) & set(ordered_edges[(i + 1) % len(ordered_edges)]))
        expected = sorted([center] + link_shared)
        ok = shared_vertices == expected and len(link_shared) == 1
        shared_ok += int(ok)
        adjacent.append(f"{fa}-{fb}:{'/'.join(map(str, shared_vertices))}")
    endpoints = sorted(v for v in link_vertices if degree[v] == 1)
    rows.append({
        "vertex": center, "link_kind": kind,
        "link_vertices": ";".join(map(str, link_vertices)),
        "link_vertex_count": len(link_vertices),
        "mesh_edges": ";".join(f"{a}-{b}" for a, b in mesh_edges),
        "mesh_edge_count": len(mesh_edges),
        "unique_mesh_edge_count": len(set(mesh_edges)),
        "link_degrees": ";".join(f"{v}:{degree[v]}" for v in link_vertices),
        "endpoint_link_vertices": ";".join(map(str, endpoints)),
        "endpoint_count": len(endpoints),
        "adjacent_face_shared_edges": ";".join(adjacent),
        "adjacent_pair_count": pair_count,
        "adjacent_shared_edge_ok": shared_ok,
        "correspondence_complete": int(len(link_vertices) == len(set(mesh_edges))),
    })

kind_distribution = Counter(r["link_kind"] for r in rows)
block_membership = read_csv("priority409-block-vertex-membership.csv")
block_edges = read_csv("priority409-block-edge-membership.csv")
summary = [
    {"metric": "vertices", "value": len(rows)},
    {"metric": "link_kind_distribution", "value": ";".join(f"{k}:{kind_distribution[k]}" for k in sorted(kind_distribution))},
    {"metric": "link_vertex_records", "value": sum(r["link_vertex_count"] for r in rows)},
    {"metric": "mesh_edge_records", "value": sum(r["mesh_edge_count"] for r in rows)},
    {"metric": "correspondence_complete_vertices", "value": sum(r["correspondence_complete"] for r in rows)},
    {"metric": "adjacent_face_pairs", "value": sum(r["adjacent_pair_count"] for r in rows)},
    {"metric": "adjacent_shared_edge_ok", "value": sum(r["adjacent_shared_edge_ok"] for r in rows)},
    {"metric": "open_endpoint_total", "value": sum(r["endpoint_count"] for r in rows if r["link_kind"] == "open")},
    {"metric": "closed_endpoint_total", "value": sum(r["endpoint_count"] for r in rows if r["link_kind"] == "closed")},
    {"metric": "blocks", "value": len({r["block_ids"] for r in block_edges})},
    {"metric": "articulations", "value": sum(1 for r in block_membership if int(r["block_count"]) >= 2)},
    {"metric": "block_pairs", "value": len(read_csv("priority409-block-pair-sharing.csv"))},
    {"metric": "edges", "value": len(block_edges)},
]
write_csv("priority409-vertex-link-mesh-edges.csv", rows,
          ["vertex","link_kind","link_vertices","link_vertex_count","mesh_edges","mesh_edge_count",
           "unique_mesh_edge_count","link_degrees","endpoint_link_vertices","endpoint_count",
           "adjacent_face_shared_edges","adjacent_pair_count","adjacent_shared_edge_ok","correspondence_complete"])
write_csv("priority409-vertex-link-mesh-edges-summary.csv", summary, ["metric","value"])
print(f"vertices={len(rows)} link_vertices={sum(r['link_vertex_count'] for r in rows)} adjacent_ok={sum(r['adjacent_shared_edge_ok'] for r in rows)}")
