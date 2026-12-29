"""Independent v205 link-vertex to mesh-edge check from OBJ."""
import csv, sys
from collections import Counter, defaultdict

def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

checked = {int(r["obj_face"]) for r in read_csv("priority409-obj-face-records.csv")}
faces = {}
with open("c1-grey-3d-v247.obj") as f:
    index = 0
    for line in f:
        if line.startswith("f "):
            if index in checked:
                faces[index] = [int(t.split("/")[0]) for t in line.split()[1:]]
            index += 1

edges_by_vertex = defaultdict(list)
face_by_link_edge = {}
for face, vertices in faces.items():
    for i, vertex in enumerate(vertices):
        others = tuple(sorted((vertices[(i+1)%3], vertices[(i+2)%3])))
        edges_by_vertex[vertex].append(others)
        face_by_link_edge[(vertex, others)] = face

rows = []
for center in sorted(edges_by_vertex):
    link_edges_all = edges_by_vertex[center]
    link_vertices_all = sorted({v for e in link_edges_all for v in e})
    successor = defaultdict(list); degree_all = Counter()
    for a, b in link_edges_all:
        successor[a].append(b); successor[b].append(a); degree_all[a] += 1; degree_all[b] += 1
    for v in successor: successor[v].sort(reverse=True)
    kind = "closed" if len(link_edges_all) - len(link_vertices_all) + 1 > 0 else "open"
    endpoints_all = sorted(v for v in link_vertices_all if degree_all[v] == 1)
    start = endpoints_all[0] if kind == "open" else min(link_vertices_all)
    ordered_edges = []; previous = None; current = start
    while len(ordered_edges) < len(link_edges_all):
        choices = [v for v in successor[current] if v != previous]
        if not choices: break
        nxt = choices[-1]
        ordered_edges.append(tuple(sorted((current, nxt))))
        previous, current = current, nxt
    face_ids = [face_by_link_edge[(center, e)] for e in ordered_edges]
    degree = Counter()
    for a, b in ordered_edges: degree[a] += 1; degree[b] += 1
    link_vertices = []
    for a, b in ordered_edges:
        for v in (a, b):
            if v not in link_vertices: link_vertices.append(v)
    mesh_edges = [tuple(sorted((center, v))) for v in link_vertices]
    adjacent = []; pair_count = len(face_ids) if kind == "closed" else max(len(face_ids)-1, 0); shared_ok = 0
    for i in range(pair_count):
        fa = face_ids[i]; fb = face_ids[(i+1) % len(face_ids)]
        shared_vertices = sorted(set(faces[fa]) & set(faces[fb]))
        link_shared = sorted(set(ordered_edges[i]) & set(ordered_edges[(i+1) % len(ordered_edges)]))
        ok = shared_vertices == sorted([center] + link_shared) and len(link_shared) == 1
        shared_ok += int(ok)
        adjacent.append(f"{fa}-{fb}:{'/'.join(map(str, shared_vertices))}")
    endpoints = sorted(v for v in link_vertices if degree[v] == 1)
    rows.append({
        "vertex": str(center), "link_kind": kind,
        "link_vertices": ";".join(map(str, link_vertices)),
        "link_vertex_count": str(len(link_vertices)),
        "mesh_edges": ";".join(f"{a}-{b}" for a, b in mesh_edges),
        "mesh_edge_count": str(len(mesh_edges)),
        "unique_mesh_edge_count": str(len(set(mesh_edges))),
        "link_degrees": ";".join(f"{v}:{degree[v]}" for v in link_vertices),
        "endpoint_link_vertices": ";".join(map(str, endpoints)),
        "endpoint_count": str(len(endpoints)),
        "adjacent_face_shared_edges": ";".join(adjacent),
        "adjacent_pair_count": str(pair_count),
        "adjacent_shared_edge_ok": str(shared_ok),
        "correspondence_complete": str(int(len(link_vertices) == len(set(mesh_edges)))),
    })

kind_distribution = Counter(r["link_kind"] for r in rows)
block_membership = read_csv("priority409-block-vertex-membership.csv")
block_edges = read_csv("priority409-block-edge-membership.csv")
summary = [
    {"metric": "vertices", "value": str(len(rows))},
    {"metric": "link_kind_distribution", "value": ";".join(f"{k}:{kind_distribution[k]}" for k in sorted(kind_distribution))},
    {"metric": "link_vertex_records", "value": str(sum(int(r["link_vertex_count"]) for r in rows))},
    {"metric": "mesh_edge_records", "value": str(sum(int(r["mesh_edge_count"]) for r in rows))},
    {"metric": "correspondence_complete_vertices", "value": str(sum(int(r["correspondence_complete"]) for r in rows))},
    {"metric": "adjacent_face_pairs", "value": str(sum(int(r["adjacent_pair_count"]) for r in rows))},
    {"metric": "adjacent_shared_edge_ok", "value": str(sum(int(r["adjacent_shared_edge_ok"]) for r in rows))},
    {"metric": "open_endpoint_total", "value": str(sum(int(r["endpoint_count"]) for r in rows if r["link_kind"]=="open"))},
    {"metric": "closed_endpoint_total", "value": str(sum(int(r["endpoint_count"]) for r in rows if r["link_kind"]=="closed"))},
    {"metric": "blocks", "value": str(len({r["block_ids"] for r in block_edges}))},
    {"metric": "articulations", "value": str(sum(1 for r in block_membership if int(r["block_count"])>=2))},
    {"metric": "block_pairs", "value": str(len(read_csv("priority409-block-pair-sharing.csv")))},
    {"metric": "edges", "value": str(len(block_edges))},
]

def compare(path, expected, fields):
    actual = read_csv(path)
    ek = [tuple(r[f] for f in fields) for r in expected]
    ak = [tuple(r[f] for f in fields) for r in actual]
    missing = sum((Counter(ek)-Counter(ak)).values()); extra = sum((Counter(ak)-Counter(ek)).values())
    mismatches = sum(1 for a,b in zip(ak,ek) if a!=b) + abs(len(ak)-len(ek))
    duplicates = len(ak)-len(set(ak))
    print(f"{path}: missing={missing} extra={extra} mismatches={mismatches} duplicates={duplicates}")
    return missing==extra==mismatches==duplicates==0

fields = ["vertex","link_kind","link_vertices","link_vertex_count","mesh_edges","mesh_edge_count",
          "unique_mesh_edge_count","link_degrees","endpoint_link_vertices","endpoint_count",
          "adjacent_face_shared_edges","adjacent_pair_count","adjacent_shared_edge_ok","correspondence_complete"]
ok = compare("priority409-vertex-link-mesh-edges.csv", rows, fields)
ok &= compare("priority409-vertex-link-mesh-edges-summary.csv", summary, ["metric","value"])
print("MATCH" if ok else "MISMATCH"); sys.exit(0 if ok else 1)
