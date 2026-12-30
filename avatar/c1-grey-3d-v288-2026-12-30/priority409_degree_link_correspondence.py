import csv
from collections import Counter

degrees = {}
with open('priority409-edge-degree-reconstruction.csv', newline='') as f:
    for row in csv.DictReader(f):
        degrees[int(row['vertex'])] = row
rows = []
with open('priority409-vertex-link.csv', newline='') as f:
    for row in csv.DictReader(f):
        v = int(row['vertex']); d = degrees[v]
        total_ok = int(d['total_degree']) == int(row['link_vertex_count'])
        shared_ok = int(d['shared_degree']) == int(row['link_edge_count'])
        boundary_ok = int(d['boundary_degree']) == int(row['endpoints'])
        rows.append({'vertex': v, 'link_kind': row['link_kind'],
                     'total_degree': d['total_degree'], 'link_vertex_count': row['link_vertex_count'], 'total_match': int(total_ok),
                     'shared_degree': d['shared_degree'], 'link_edge_count': row['link_edge_count'], 'shared_match': int(shared_ok),
                     'boundary_degree': d['boundary_degree'], 'link_endpoints': row['endpoints'], 'boundary_match': int(boundary_ok)})
rows.sort(key=lambda r: r['vertex'])
with open('priority409-degree-link-correspondence.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
kinds = Counter(r['link_kind'] for r in rows)
summary = [('vertices', len(rows)), ('open_vertices', kinds['open']), ('closed_vertices', kinds['closed']),
           ('total_match_vertices', sum(r['total_match'] for r in rows)),
           ('shared_match_vertices', sum(r['shared_match'] for r in rows)),
           ('boundary_match_vertices', sum(r['boundary_match'] for r in rows)),
           ('open_all_match', sum(1 for r in rows if r['link_kind'] == 'open' and r['total_match'] and r['shared_match'] and r['boundary_match'])),
           ('closed_all_match', sum(1 for r in rows if r['link_kind'] == 'closed' and r['total_match'] and r['shared_match'] and r['boundary_match'])),
           ('mismatches', sum(1 for r in rows if not (r['total_match'] and r['shared_match'] and r['boundary_match'])))]
with open('priority409-degree-link-correspondence-summary.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['metric', 'value']); w.writerows(summary)
print(summary)
