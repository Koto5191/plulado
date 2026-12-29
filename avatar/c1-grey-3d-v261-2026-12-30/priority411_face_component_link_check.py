import csv
from collections import Counter, defaultdict

# Independent inspection: rebuild face-graph components and vertex link graphs
# directly from the OBJ checked face records. The main aggregate CSVs are
# read only at the comparison stage, never as aggregation input.
checked = []
with open('priority409-obj-face-records.csv', newline='') as f:
    for row in csv.DictReader(f):
        checked.append(int(row['obj_face']))

faces = []
with open('c1-grey-3d-v261.obj') as f:
    for line in f:
        if line.startswith('f '):
            faces.append([int(t.split('/')[0]) for t in line.split()[1:4]])

# Face graph: nodes are checked faces; faces sharing an edge are connected.
edge_faces = defaultdict(list)
for idx in checked:
    vs = faces[idx]
    for i in range(3):
        edge = tuple(sorted((vs[i], vs[(i + 1) % 3])))
        edge_faces[edge].append(idx)
adj = defaultdict(set)
for fs in edge_faces.values():
    for a in fs:
        for b in fs:
            if a != b:
                adj[a].add(b)
seen = set()
components = []
for idx in checked:
    if idx in seen:
        continue
    stack = [idx]
    seen.add(idx)
    comp = []
    while stack:
        x = stack.pop()
        comp.append(x)
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    components.append(sorted(comp))
components.sort(key=lambda c: c[0])
face_component = {}
for i, comp in enumerate(components, 1):
    for face in comp:
        face_component[face] = i

# Vertex link graphs rebuilt from OBJ faces.
incident = defaultdict(list)
for idx in checked:
    vs = faces[idx]
    for v in vs:
        incident[v].append(vs)

vertex_components = defaultdict(set)
vertex_face_count = Counter()
for idx in checked:
    for v in faces[idx]:
        vertex_face_count[v] += 1
        vertex_components[v].add(face_component[idx])

expected_assignment = {}
per_component = {i: [] for i in range(1, len(components) + 1)}
status_counts = Counter()
link_info = {}
for v in sorted(incident):
    nodes = set()
    edges = []
    for vs in incident[v]:
        others = [x for x in vs if x != v]
        if len(others) == 1:
            others = [others[0], others[0]]
        nodes.update(others)
        edges.append(tuple(others))
    nodes = sorted(nodes)
    deg = {n: 0 for n in nodes}
    ladj = defaultdict(set)
    loops = 0
    for a, b in edges:
        if a == b:
            loops += 1
            deg[a] += 2
            ladj[a].add(b)
        else:
            deg[a] += 1
            deg[b] += 1
            ladj[a].add(b)
            ladj[b].add(a)
    lseen = set()
    lcomps = 0
    for n in nodes:
        if n in lseen:
            continue
        lcomps += 1
        stack = [n]
        lseen.add(n)
        while stack:
            x = stack.pop()
            for y in ladj[x]:
                if y not in lseen:
                    lseen.add(y)
                    stack.append(y)
    pair_counts = Counter(tuple(sorted(e)) for e in edges if e[0] != e[1])
    dup = sum(c - 1 for c in pair_counts.values() if c > 1)
    dvals = [deg[n] for n in nodes]
    d1 = sum(1 for d in dvals if d == 1)
    kind = 'closed' if d1 == 0 else 'open'
    if lcomps == 1 and len(nodes) >= 2 and d1 == 2 and all(d == 2 for d in dvals if d != 1) and loops == 0 and dup == 0:
        cls = 'path'
    elif lcomps == 1 and len(nodes) >= 3 and all(d == 2 for d in dvals) and loops == 0 and dup == 0:
        cls = 'cycle'
    else:
        cls = 'other'
    link_info[v] = (kind, cls, len(nodes), len(edges), lcomps)
    comps = sorted(vertex_components.get(v, set()))
    if len(comps) == 1:
        status = 'unique'
        comp_value = str(comps[0])
        per_component[comps[0]].append(v)
    elif len(comps) == 0:
        status = 'none'
        comp_value = ''
    else:
        status = 'multiple'
        comp_value = ''
    status_counts[status] += 1
    expected_assignment[str(v)] = {
        'vertex': str(v), 'component_index': comp_value,
        'assignment_status': status,
        'component_indices': ';'.join(map(str, comps)),
        'checked_face_count': str(vertex_face_count[v]),
        'link_kind': kind, 'classification': cls,
        'link_vertex_count': str(len(nodes)),
        'link_edge_count': str(len(edges)),
        'link_component_count': str(lcomps),
    }

expected_components = {}
for i, comp in enumerate(components, 1):
    vs = per_component[i]
    kinds = Counter(link_info[v][0] for v in vs)
    classes = Counter(link_info[v][1] for v in vs)
    expected_components[str(i)] = {
        'component_index': str(i), 'face_count': str(len(comp)),
        'vertex_count': str(len(vs)),
        'open_vertices': str(kinds['open']),
        'closed_vertices': str(kinds['closed']),
        'path_vertices': str(classes['path']),
        'cycle_vertices': str(classes['cycle']),
        'other_vertices': str(classes['other']),
        'link_vertex_total': str(sum(link_info[v][2] for v in vs)),
        'link_edge_total': str(sum(link_info[v][3] for v in vs)),
        'link_component_total': str(sum(link_info[v][4] for v in vs)),
    }

vertices = sorted(incident)
kinds_all = Counter(link_info[v][0] for v in vertices)
classes_all = Counter(link_info[v][1] for v in vertices)
expected_summary = {
    'face_graph_components': str(len(components)),
    'checked_faces': str(sum(len(c) for c in components)),
    'vertices': str(len(vertices)),
    'unique_assignment_vertices': str(status_counts['unique']),
    'no_assignment_vertices': str(status_counts['none']),
    'multiple_assignment_vertices': str(status_counts['multiple']),
    'component_vertex_total': str(sum(len(v) for v in per_component.values())),
    'open_vertices': str(kinds_all['open']),
    'closed_vertices': str(kinds_all['closed']),
    'path_vertices': str(classes_all['path']),
    'cycle_vertices': str(classes_all['cycle']),
    'other_vertices': str(classes_all['other']),
    'link_vertex_total': str(sum(link_info[v][2] for v in vertices)),
    'link_edge_total': str(sum(link_info[v][3] for v in vertices)),
    'link_component_total': str(sum(link_info[v][4] for v in vertices)),
    'component_open_total': str(sum(int(r['open_vertices']) for r in expected_components.values())),
    'component_closed_total': str(sum(int(r['closed_vertices']) for r in expected_components.values())),
    'component_path_total': str(sum(int(r['path_vertices']) for r in expected_components.values())),
    'component_cycle_total': str(sum(int(r['cycle_vertices']) for r in expected_components.values())),
    'component_other_total': str(sum(int(r['other_vertices']) for r in expected_components.values())),
    'component_link_vertex_total': str(sum(int(r['link_vertex_total']) for r in expected_components.values())),
    'component_link_edge_total': str(sum(int(r['link_edge_total']) for r in expected_components.values())),
    'component_link_component_total': str(sum(int(r['link_component_total']) for r in expected_components.values())),
}


def load(path, key):
    actual = {}
    dups = 0
    with open(path, newline='') as f:
        for row in csv.DictReader(f):
            k = row[key]
            if k in actual:
                dups += 1
            actual[k] = row
    return actual, dups


def compare(name, exp, path, key):
    actual, dups = load(path, key)
    missing = len(set(exp) - set(actual))
    extra = len(set(actual) - set(exp))
    mismatches = sum(1 for k in set(exp) & set(actual) if exp[k] != actual[k])
    print(f'{name} missing={missing} extra={extra} mismatches={mismatches} duplicates={dups}')
    return missing + extra + mismatches + dups


total = 0
total += compare('assignment', expected_assignment,
                 'priority411-vertex-face-component.csv', 'vertex')
total += compare('components', expected_components,
                 'priority411-face-component-link.csv', 'component_index')
actual_summary = {}
sdups = 0
with open('priority411-face-component-link-summary.csv', newline='') as f:
    for row in csv.DictReader(f):
        if row['metric'] in actual_summary:
            sdups += 1
        actual_summary[row['metric']] = row['value']
smiss = len(set(expected_summary) - set(actual_summary))
sextra = len(set(actual_summary) - set(expected_summary))
smis = sum(1 for k in set(expected_summary) & set(actual_summary)
           if expected_summary[k] != actual_summary[k])
print(f'summary missing={smiss} extra={sextra} mismatches={smis} duplicates={sdups}')
total += smiss + sextra + smis + sdups
print('MATCH' if total == 0 else 'MISMATCH')
