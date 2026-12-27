"""v202: ordered vertex-link path/cycle reconstruction."""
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

rows = []
for r in read_csv("priority409-vertex-link.csv"):
    vertex = int(r["vertex"])
    kind = r["link_kind"]
    link_vertices = list(map(int, r["link_vertices"].split(";"))) if r["link_vertices"] else []
    link_edges = []
    adjacency = defaultdict(list)
    degree = Counter()
    if r["link_edges"]:
        for item in r["link_edges"].split(";"):
            a, b = map(int, item.split("-"))
            link_edges.append(tuple(sorted((a, b))))
            adjacency[a].append(b)
            adjacency[b].append(a)
            degree[a] += 1
            degree[b] += 1
    for v in adjacency:
        adjacency[v].sort()
    endpoints = sorted(v for v in link_vertices if degree[v] == 1)
    start = endpoints[0] if kind == "open" else min(link_vertices)
    ordered = [start]
    ordered_edges = []
    previous = None
    current = start
    while len(ordered_edges) < len(link_edges):
        choices = [v for v in adjacency[current] if v != previous]
        if not choices:
            break
        nxt = choices[0]
        ordered_edges.append(tuple(sorted((current, nxt))))
        previous, current = current, nxt
        if kind == "open" or current != start:
            ordered.append(current)
    coverage = int(Counter(ordered_edges) == Counter(link_edges)
                   and Counter(ordered) == Counter(link_vertices))
    consecutive = int(all(tuple(sorted((ordered[i], ordered[(i + 1) % len(ordered)])))
                          in Counter(link_edges)
                          for i in range(len(ordered_edges))))
    closed_return = int(kind == "closed" and current == start
                        and len(ordered_edges) == len(link_edges))
    distribution = Counter(degree[v] for v in link_vertices)
    rows.append({
        "vertex": vertex,
        "link_kind": kind,
        "start": start,
        "end": ordered[-1],
        "ordered_vertices": ";".join(map(str, ordered)),
        "ordered_vertex_count": len(ordered),
        "ordered_edges": ";".join(f"{a}-{b}" for a, b in ordered_edges),
        "ordered_edge_count": len(ordered_edges),
        "coverage_complete": coverage,
        "consecutive_edges_exist": consecutive,
        "closed_return": closed_return,
        "endpoints": distribution[1],
        "internal_vertices": distribution[2],
        "branch_vertices": sum(c for d, c in distribution.items() if d >= 3),
        "isolated_vertices": distribution[0],
        "degree_distribution": ";".join(
            f"{d}:{distribution[d]}" for d in sorted(distribution)),
    })

kind_distribution = Counter(r["link_kind"] for r in rows)
block_membership = read_csv("priority409-block-vertex-membership.csv")
block_edges = read_csv("priority409-block-edge-membership.csv")
summary = [
    {"metric": "vertices", "value": len(rows)},
    {"metric": "link_kind_distribution",
     "value": ";".join(f"{k}:{kind_distribution[k]}" for k in sorted(kind_distribution))},
    {"metric": "ordered_vertex_records", "value": sum(r["ordered_vertex_count"] for r in rows)},
    {"metric": "ordered_edge_records", "value": sum(r["ordered_edge_count"] for r in rows)},
    {"metric": "coverage_complete_vertices", "value": sum(r["coverage_complete"] for r in rows)},
    {"metric": "consecutive_edges_exist_vertices",
     "value": sum(r["consecutive_edges_exist"] for r in rows)},
    {"metric": "closed_return_vertices", "value": sum(r["closed_return"] for r in rows)},
    {"metric": "open_endpoint_pairs",
     "value": sum(1 for r in rows if r["link_kind"] == "open" and r["endpoints"] == 2)},
    {"metric": "closed_all_degree_two",
     "value": sum(1 for r in rows if r["link_kind"] == "closed"
                  and r["internal_vertices"] == r["ordered_vertex_count"])},
    {"metric": "total_endpoints", "value": sum(r["endpoints"] for r in rows)},
    {"metric": "total_internal_vertices", "value": sum(r["internal_vertices"] for r in rows)},
    {"metric": "total_branch_vertices", "value": sum(r["branch_vertices"] for r in rows)},
    {"metric": "total_isolated_vertices", "value": sum(r["isolated_vertices"] for r in rows)},
    {"metric": "blocks", "value": len({r["block_ids"] for r in block_edges})},
    {"metric": "articulations",
     "value": sum(1 for r in block_membership if int(r["block_count"]) >= 2)},
    {"metric": "block_pairs", "value": len(read_csv("priority409-block-pair-sharing.csv"))},
    {"metric": "edges", "value": len(block_edges)},
]

write_csv("priority409-vertex-link-order.csv", rows,
          ["vertex", "link_kind", "start", "end", "ordered_vertices",
           "ordered_vertex_count", "ordered_edges", "ordered_edge_count",
           "coverage_complete", "consecutive_edges_exist", "closed_return",
           "endpoints", "internal_vertices", "branch_vertices",
           "isolated_vertices", "degree_distribution"])
write_csv("priority409-vertex-link-order-summary.csv", summary, ["metric", "value"])
print(f"vertices={len(rows)} closed={kind_distribution['closed']} "
      f"open={kind_distribution['open']} coverage={sum(r['coverage_complete'] for r in rows)}")
