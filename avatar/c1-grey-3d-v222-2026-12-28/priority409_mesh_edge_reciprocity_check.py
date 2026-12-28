import csv
from collections import Counter, defaultdict

checked = []
with open('priority409-obj-face-records.csv', newline='') as f:
    for row in csv.DictReader(f):
        checked.append(int(row['obj_face']))

faces = []
with open('c1-grey-3d-v222.obj') as f:
    for line in f:
        if line.startswith('f '):
            faces.append([int(t.split('/')[0]) for t in line.split()[1:4]])

edge_faces = Counter()
for idx in checked:
    vs = faces[idx]
    for i in range(3):
        edge_faces[tuple(sorted((vs[i], vs[(i + 1) % 3])))] += 1

expected = {}
for edge in sorted(edge_faces):
    cls = 'boundary' if edge_faces[edge] == 1 else 'shared'
    expected[f'{edge[0]}-{edge[1]}'] = {
        'edge': f'{edge[0]}-{edge[1]}',
        'record_count': '2',
        'centers': f'{edge[0]};{edge[1]}',
        'both_ends_recorded': '1',
        'one_sided': '0',
        'same_direction_duplicate': '0',
        'classification': cls,
    }

actual = {}
dups = 0
with open('priority409-mesh-edge-reciprocity.csv', newline='') as f:
    for row in csv.DictReader(f):
        if row['edge'] in actual:
            dups += 1
        actual[row['edge']] = row

missing = len(set(expected) - set(actual))
extra = len(set(actual) - set(expected))
mismatches = sum(1 for k in set(expected) & set(actual) if expected[k] != actual[k])

exp_summary = {
    'correspondence_records': '1652',
    'unique_undirected_edges': str(len(expected)),
    'both_ends_recorded_edges': str(len(expected)),
    'one_sided_edges': '0',
    'same_direction_duplicate_edges': '0',
    'boundary_edges': str(sum(v['classification'] == 'boundary' for v in expected.values())),
    'shared_edges': str(sum(v['classification'] == 'shared' for v in expected.values())),
    'unclassified_edges': '0',
    'boundary_set_size': str(sum(v['classification'] == 'boundary' for v in expected.values())),
    'shared_set_size': str(sum(v['classification'] == 'shared' for v in expected.values())),
    'expected_total_edges': '826',
    'total_matches_expected': str(int(len(expected) == 826)),
}
act_summary = {}
sdups = 0
with open('priority409-mesh-edge-reciprocity-summary.csv', newline='') as f:
    for row in csv.DictReader(f):
        if row['metric'] in act_summary:
            sdups += 1
        act_summary[row['metric']] = row['value']
smissing = len(set(exp_summary) - set(act_summary))
sextra = len(set(act_summary) - set(exp_summary))
smismatch = sum(1 for k in set(exp_summary) & set(act_summary) if exp_summary[k] != act_summary[k])

print(f'main missing={missing} extra={extra} mismatches={mismatches} duplicates={dups}')
print(f'summary missing={smissing} extra={sextra} mismatches={smismatch} duplicates={sdups}')
ok = not any([missing, extra, mismatches, dups, smissing, sextra, smismatch, sdups])
print('MATCH' if ok else 'MISMATCH')
