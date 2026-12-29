import csv
from collections import Counter, defaultdict

checked = []
with open('priority409-obj-face-records.csv', newline='') as f:
    for row in csv.DictReader(f):
        checked.append(int(row['obj_face']))
faces = []
with open('c1-grey-3d-v252.obj') as f:
    for line in f:
        if line.startswith('f '):
            faces.append([int(t.split('/')[0]) for t in line.split()[1:4]])
edge_faces = Counter(); incident = defaultdict(list)
for idx in checked:
    vs = faces[idx]
    for v in vs:
        incident[v].append(vs)
    for i in range(3):
        edge_faces[tuple(sorted((vs[i], vs[(i + 1) % 3])))] += 1
boundary = Counter(); shared = Counter()
for (a, b), n in edge_faces.items():
    t = boundary if n == 1 else shared
    t[a] += 1; t[b] += 1
expected = {}
for v in sorted(incident):
    link_vertices = set(); link_edges = set()
    for vs in incident[v]:
        others = [x for x in vs if x != v]
        link_vertices.update(others)
        link_edges.add(tuple(sorted(others)))
    deg = Counter()
    for a, b in link_edges:
        deg[a] += 1; deg[b] += 1
    endpoints = sum(1 for x in link_vertices if deg[x] == 1)
    kind = 'closed' if endpoints == 0 else 'open'
    expected[str(v)] = {'vertex': str(v), 'link_kind': kind,
                        'total_degree': str(boundary[v] + shared[v]), 'link_vertex_count': str(len(link_vertices)),
                        'total_match': str(int(boundary[v] + shared[v] == len(link_vertices))),
                        'shared_degree': str(shared[v]), 'link_edge_count': str(len(link_edges)),
                        'shared_match': str(int(shared[v] == len(link_edges))),
                        'boundary_degree': str(boundary[v]), 'link_endpoints': str(endpoints),
                        'boundary_match': str(int(boundary[v] == endpoints))}
actual = {}; dups = 0
with open('priority409-degree-link-correspondence.csv', newline='') as f:
    for row in csv.DictReader(f):
        if row['vertex'] in actual: dups += 1
        actual[row['vertex']] = row
missing = len(set(expected) - set(actual)); extra = len(set(actual) - set(expected))
mismatches = sum(1 for k in set(expected) & set(actual) if expected[k] != actual[k])
vals = list(expected.values()); kinds = Counter(r['link_kind'] for r in vals)
exp_summary = {'vertices': str(len(vals)), 'open_vertices': str(kinds['open']), 'closed_vertices': str(kinds['closed']),
               'total_match_vertices': str(sum(int(r['total_match']) for r in vals)),
               'shared_match_vertices': str(sum(int(r['shared_match']) for r in vals)),
               'boundary_match_vertices': str(sum(int(r['boundary_match']) for r in vals)),
               'open_all_match': str(sum(1 for r in vals if r['link_kind'] == 'open' and r['total_match'] == '1' and r['shared_match'] == '1' and r['boundary_match'] == '1')),
               'closed_all_match': str(sum(1 for r in vals if r['link_kind'] == 'closed' and r['total_match'] == '1' and r['shared_match'] == '1' and r['boundary_match'] == '1')),
               'mismatches': str(sum(1 for r in vals if not (r['total_match'] == '1' and r['shared_match'] == '1' and r['boundary_match'] == '1')))}
act_summary = {}; sdups = 0
with open('priority409-degree-link-correspondence-summary.csv', newline='') as f:
    for row in csv.DictReader(f):
        if row['metric'] in act_summary: sdups += 1
        act_summary[row['metric']] = row['value']
smissing = len(set(exp_summary) - set(act_summary)); sextra = len(set(act_summary) - set(exp_summary))
smismatch = sum(1 for k in set(exp_summary) & set(act_summary) if exp_summary[k] != act_summary[k])
print(f'main missing={missing} extra={extra} mismatches={mismatches} duplicates={dups}')
print(f'summary missing={smissing} extra={sextra} mismatches={smismatch} duplicates={sdups}')
print('MATCH' if not any([missing, extra, mismatches, dups, smissing, sextra, smismatch, sdups]) else 'MISMATCH')
