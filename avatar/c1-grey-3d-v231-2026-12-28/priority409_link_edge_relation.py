import csv

rows = []
with open('priority409-degree-link-correspondence.csv', newline='') as f:
    for r in csv.DictReader(f):
        kind = r['link_kind']
        shared = int(r['shared_degree'])
        edges = int(r['link_edge_count'])
        expected = shared + 1 if kind == 'open' else shared
        rows.append({
            'vertex': r['vertex'],
            'link_kind': kind,
            'link_vertex_count': r['link_vertex_count'],
            'link_edge_count': r['link_edge_count'],
            'shared_degree': r['shared_degree'],
            'boundary_degree': r['boundary_degree'],
            'expected_link_edge_count': str(expected),
            'relation_match': str(int(edges == expected)),
        })
rows.sort(key=lambda r: int(r['vertex']))
with open('priority409-link-edge-relation.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
open_rows = [r for r in rows if r['link_kind'] == 'open']
closed_rows = [r for r in rows if r['link_kind'] == 'closed']
summary = [
    ('vertices', len(rows)),
    ('open_vertices', len(open_rows)),
    ('closed_vertices', len(closed_rows)),
    ('open_relation_match', sum(int(r['relation_match']) for r in open_rows)),
    ('closed_relation_match', sum(int(r['relation_match']) for r in closed_rows)),
    ('relation_match_vertices', sum(int(r['relation_match']) for r in rows)),
    ('relation_mismatches', sum(1 - int(r['relation_match']) for r in rows)),
]
with open('priority409-link-edge-relation-summary.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['metric', 'value'])
    w.writerows(summary)
for k, v in summary:
    print(k, v)
