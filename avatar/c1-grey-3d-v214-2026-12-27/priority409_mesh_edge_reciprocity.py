import csv
from collections import Counter, defaultdict

records = defaultdict(list)
with open('priority409-vertex-link-mesh-edges.csv', newline='') as f:
    for row in csv.DictReader(f):
        center = int(row['vertex'])
        for item in row['mesh_edges'].split(';'):
            a, b = map(int, item.split('-'))
            edge = tuple(sorted((a, b)))
            other = b if a == center else a
            records[edge].append((center, other))

boundary = set()
with open('priority409-boundary-edges.csv', newline='') as f:
    for row in csv.DictReader(f):
        a, b = map(int, row['boundary_edge'].split('-'))
        boundary.add(tuple(sorted((a, b))))

shared = set()
with open('priority409-shared-edge-occurrences.csv', newline='') as f:
    for row in csv.DictReader(f):
        a, b = map(int, row['shared_edge'].split('-'))
        shared.add(tuple(sorted((a, b))))

rows = []
for edge in sorted(records):
    recs = records[edge]
    centers = [c for c, _ in recs]
    both_ends = sorted(centers) == sorted(edge)
    same_direction_dup = len(centers) != len(set(centers))
    one_sided = len(recs) == 1
    cls = 'boundary' if edge in boundary else ('shared' if edge in shared else 'unclassified')
    rows.append({
        'edge': f'{edge[0]}-{edge[1]}',
        'record_count': len(recs),
        'centers': ';'.join(map(str, sorted(centers))),
        'both_ends_recorded': int(both_ends),
        'one_sided': int(one_sided),
        'same_direction_duplicate': int(same_direction_dup),
        'classification': cls,
    })

with open('priority409-mesh-edge-reciprocity.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

summary = [
    ('correspondence_records', sum(len(v) for v in records.values())),
    ('unique_undirected_edges', len(records)),
    ('both_ends_recorded_edges', sum(r['both_ends_recorded'] for r in rows)),
    ('one_sided_edges', sum(r['one_sided'] for r in rows)),
    ('same_direction_duplicate_edges', sum(r['same_direction_duplicate'] for r in rows)),
    ('boundary_edges', sum(r['classification'] == 'boundary' for r in rows)),
    ('shared_edges', sum(r['classification'] == 'shared' for r in rows)),
    ('unclassified_edges', sum(r['classification'] == 'unclassified' for r in rows)),
    ('boundary_set_size', len(boundary)),
    ('shared_set_size', len(shared)),
    ('expected_total_edges', 826),
    ('total_matches_expected', int(len(records) == 826)),
]
with open('priority409-mesh-edge-reciprocity-summary.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['metric', 'value'])
    w.writerows(summary)
print(summary)
