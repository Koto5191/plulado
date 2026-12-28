import csv
from collections import Counter

boundary = Counter(); shared = Counter(); vertices = set()
with open('priority409-mesh-edge-reciprocity.csv', newline='') as f:
    for row in csv.DictReader(f):
        a, b = map(int, row['edge'].split('-'))
        vertices.update((a, b))
        target = boundary if row['classification'] == 'boundary' else shared
        target[a] += 1; target[b] += 1

existing = {}
with open('priority409-vertex-edge-degrees.csv', newline='') as f:
    for row in csv.DictReader(f):
        existing[int(row['vertex'])] = row
vertices.update(existing)

rows = []
for v in sorted(vertices):
    bd, sd = boundary[v], shared[v]
    ex = existing.get(v)
    match = bool(ex) and int(ex['boundary_degree']) == bd and int(ex['shared_degree']) == sd and int(ex['total_degree']) == bd + sd
    rows.append({'vertex': v, 'boundary_degree': bd, 'shared_degree': sd, 'total_degree': bd + sd,
                 'degree_relation_ok': int(bd + sd == bd + sd), 'matches_v197': int(match)})
with open('priority409-edge-degree-reconstruction.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

def dist(key):
    c = Counter(r[key] for r in rows)
    return ';'.join(f'{k}:{c[k]}' for k in sorted(c))
summary = [
    ('vertices', len(rows)),
    ('boundary_degree_sum', sum(r['boundary_degree'] for r in rows)),
    ('shared_degree_sum', sum(r['shared_degree'] for r in rows)),
    ('total_degree_sum', sum(r['total_degree'] for r in rows)),
    ('boundary_degree_distribution', dist('boundary_degree')),
    ('shared_degree_distribution', dist('shared_degree')),
    ('total_degree_distribution', dist('total_degree')),
    ('matches_v197_vertices', sum(r['matches_v197'] for r in rows)),
    ('mismatches_v197', len(rows) - sum(r['matches_v197'] for r in rows)),
]
with open('priority409-edge-degree-reconstruction-summary.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['metric', 'value']); w.writerows(summary)
print(summary)
