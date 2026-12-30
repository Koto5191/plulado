"""Independent v202 ordered vertex-link check from OBJ."""
import csv
import sys
from collections import Counter, defaultdict

def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

checked = {int(r["obj_face"]) for r in read_csv("priority409-obj-face-records.csv")}
faces = {}
with open("c1-grey-3d-v279.obj") as f:
    index = 0
    for line in f:
        if line.startswith("f "):
            if index in checked:
                faces[index] = [int(token.split("/")[0]) for token in line.split()[1:]]
            index += 1
if set(faces) != checked:
    raise ValueError("checked faces not reconstructed from OBJ")

edges_by_vertex = defaultdict(list)
for vertices in faces.values():
    for i, vertex in enumerate(vertices):
        others = tuple(sorted((vertices[(i + 1) % 3], vertices[(i + 2) % 3])))
        edges_by_vertex[vertex].append(others)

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
    cyclomatic = len(link_edges) - len(link_vertices) + 1
    kind = "closed" if cyclomatic > 0 else "open"
    endpoints = sorted(v for v in link_vertices if degree[v] == 1)
    start = endpoints[0] if kind == "open" else min(link_vertices)
    # Independent stack walk: pop smallest available successor from reversed lists.
    ordered = [start]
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
        if kind == "open" or current != start:
            ordered.append(current)
    coverage = int(Counter(ordered_edges) == Counter(link_edges)
                   and Counter(ordered) == Counter(link_vertices))
    edge_counter = Counter(link_edges)
    consecutive = int(all(
        tuple(sorted((ordered[i], ordered[(i + 1) % len(ordered)]))) in edge_counter
        for i in range(len(ordered_edges))))
    closed_return = int(kind == "closed" and current == start
                        and len(ordered_edges) == len(link_edges))
    distribution = Counter(degree[v] for v in link_vertices)
    rows.append({
        "vertex": str(vertex),
        "link_kind": kind,
        "start": str(start),
        "end": str(ordered[-1]),
        "ordered_vertices": ";".join(map(str, ordered)),
        "ordered_vertex_count": str(len(ordered)),
        "ordered_edges": ";".join(f"{a}-{b}" for a, b in ordered_edges),
        "ordered_edge_count": str(len(ordered_edges)),
        "coverage_complete": str(coverage),
        "consecutive_edges_exist": str(consecutive),
        "closed_return": str(closed_return),
        "endpoints": str(distribution[1]),
        "internal_vertices": str(distribution[2]),
        "branch_vertices": str(sum(c for d, c in distribution.items() if d >= 3)),
        "isolated_vertices": str(distribution[0]),
        "degree_distribution": ";".join(
            f"{d}:{distribution[d]}" for d in sorted(distribution)),
    })

kind_distribution = Counter(r["link_kind"] for r in rows)
block_membership = read_csv("priority409-block-vertex-membership.csv")
block_edges = read_csv("priority409-block-edge-membership.csv")
summary = [
    {"metric": "vertices", "value": str(len(rows))},
    {"metric": "link_kind_distribution",
     "value": ";".join(f"{k}:{kind_distribution[k]}" for k in sorted(kind_distribution))},
    {"metric": "ordered_vertex_records",
     "value": str(sum(int(r["ordered_vertex_count"]) for r in rows))},
    {"metric": "ordered_edge_records",
     "value": str(sum(int(r["ordered_edge_count"]) for r in rows))},
    {"metric": "coverage_complete_vertices",
     "value": str(sum(int(r["coverage_complete"]) for r in rows))},
    {"metric": "consecutive_edges_exist_vertices",
     "value": str(sum(int(r["consecutive_edges_exist"]) for r in rows))},
    {"metric": "closed_return_vertices",
     "value": str(sum(int(r["closed_return"]) for r in rows))},
    {"metric": "open_endpoint_pairs",
     "value": str(sum(1 for r in rows
                      if r["link_kind"] == "open" and int(r["endpoints"]) == 2))},
    {"metric": "closed_all_degree_two",
     "value": str(sum(1 for r in rows if r["link_kind"] == "closed"
                      and int(r["internal_vertices"]) == int(r["ordered_vertex_count"])))},
    {"metric": "total_endpoints", "value": str(sum(int(r["endpoints"]) for r in rows))},
    {"metric": "total_internal_vertices",
     "value": str(sum(int(r["internal_vertices"]) for r in rows))},
    {"metric": "total_branch_vertices",
     "value": str(sum(int(r["branch_vertices"]) for r in rows))},
    {"metric": "total_isolated_vertices",
     "value": str(sum(int(r["isolated_vertices"]) for r in rows))},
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

fields = ["vertex", "link_kind", "start", "end", "ordered_vertices",
          "ordered_vertex_count", "ordered_edges", "ordered_edge_count",
          "coverage_complete", "consecutive_edges_exist", "closed_return",
          "endpoints", "internal_vertices", "branch_vertices",
          "isolated_vertices", "degree_distribution"]
ok = True
ok &= compare("priority409-vertex-link-order.csv", rows, fields)
ok &= compare("priority409-vertex-link-order-summary.csv", summary, ["metric", "value"])
print("MATCH" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
