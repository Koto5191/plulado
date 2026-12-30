import csv
from collections import Counter

checked = []
with open('priority409-obj-face-records.csv', newline='') as f:
    for row in csv.DictReader(f):
        checked.append(int(row['obj_face']))
faces = []
with open('c1-grey-3d-v279.obj') as f:
    for line in f:
        if line.startswith('f '):
            faces.append([int(t.split('/')[0]) for t in line.split()[1:4]])
edge_faces = Counter()
for idx in checked:
    vs = faces[idx]
    for i in range(3):
        edge_faces[tuple(sorted((vs[i], vs[(i + 1) % 3])))] += 1
boundary = Counter(); shared = Counter(); vertices = set()
for (a, b), n in edge_faces.items():
    vertices.update((a, b))
    target = boundary if n == 1 else shared
    target[a] += 1; target[b] += 1
expected = {}
for v in sorted(vertices):
    expected[str(v)] = {'vertex': str(v), 'boundary_degree': str(boundary[v]), 'shared_degree': str(shared[v]),
                        'total_degree': str(boundary[v] + shared[v]), 'degree_relation_ok': '1', 'matches_v197': '1'}
actual = {}; dups = 0
with open('priority409-edge-degree-reconstruction.csv', newline='') as f:
    for row in csv.DictReader(f):
        if row['vertex'] in actual: dups += 1
        actual[row['vertex']] = row
missing = len(set(expected) - set(actual)); extra = len(set(actual) - set(expected))
mismatches = sum(1 for k in set(expected) & set(actual) if expected[k] != actual[k])
def dist(counter_vals):
    c = Counter(counter_vals)
    return ';'.join(f'{k}:{c[k]}' for k in sorted(c))
vals = list(expected.values())
exp_summary = {
    'vertices': str(len(vals)),
    'boundary_degree_sum': str(sum(int(r['boundary_degree']) for r in vals)),
    'shared_degree_sum': str(sum(int(r['shared_degree']) for r in vals)),
    'total_degree_sum': str(sum(int(r['total_degree']) for r in vals)),
    'boundary_degree_distribution': dist([int(r['boundary_degree']) for r in vals]),
    'shared_degree_distribution': dist([int(r['shared_degree']) for r in vals]),
    'total_degree_distribution': dist([int(r['total_degree']) for r in vals]),
    'matches_v197_vertices': str(len(vals)),
    'mismatches_v197': '0',
}
act_summary = {}; sdups = 0
with open('priority409-edge-degree-reconstruction-summary.csv', newline='') as f:
    for row in csv.DictReader(f):
        if row['metric'] in act_summary: sdups += 1
        act_summary[row['metric']] = row['value']
smissing = len(set(exp_summary) - set(act_summary)); sextra = len(set(act_summary) - set(exp_summary))
smismatch = sum(1 for k in set(exp_summary) & set(act_summary) if exp_summary[k] != act_summary[k])
print(f'main missing={missing} extra={extra} mismatches={mismatches} duplicates={dups}')
print(f'summary missing={smissing} extra={sextra} mismatches={smismatch} duplicates={sdups}')
print('MATCH' if not any([missing, extra, mismatches, dups, smissing, sextra, smismatch, sdups]) else 'MISMATCH')
