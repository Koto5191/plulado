import csv
from collections import Counter, defaultdict

# Independent inspection: rebuild face-graph components and link graphs from
# the OBJ checked face records. Component correspondence with the main
# inspection is by face-ID set, not by component order. The main aggregate
# CSVs are read only at the comparison stage.
checked = []
with open('priority409-obj-face-records.csv', newline='') as f:
    for row in csv.DictReader(f):
        checked.append(int(row['obj_face']))
faces = []
with open('c1-grey-3d-v255.obj') as f:
    for line in f:
        if line.startswith('f '):
            faces.append([int(t.split('/')[0]) for t in line.split()[1:4]])

edge_faces = defaultdict(list)
for idx in checked:
    vs = faces[idx]
    for i in range(3):
        edge_faces[tuple(sorted((vs[i], vs[(i + 1) % 3])))].append(idx)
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

# Map each independently found component to a main component index by its
# exact face-ID set.
main_sets = {}
with open('priority409-face-graph-components.csv', newline='') as f:
    for row in csv.DictReader(f):
        main_sets[frozenset(int(x) for x in row['face_list'].split(';') if x)] = \
            int(row['component_index'])
face_component = {}
component_face_count = {}
set_mismatches = 0
for comp in components:
    idx = main_sets.get(frozenset(comp))
    if idx is None:
        set_mismatches += 1
        continue
    component_face_count[idx] = len(comp)
    for face in comp:
        face_component[face] = idx
print(f'component_face_sets mismatches={set_mismatches}')

incident = defaultdict(list)
vertex_components = defaultdict(set)
for idx in checked:
    vs = faces[idx]
    for v in vs:
        incident[v].append(vs)
        if idx in face_component:
            vertex_components[v].add(face_component[idx])

expected_vertex = {}
per_component = defaultdict(list)
info = {}
unique = 0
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
    dist = Counter(deg.values())
    d1 = dist[1]
    kind = 'closed' if d1 == 0 else 'open'
    if lcomps == 1 and len(nodes) >= 2 and d1 == 2 and \
            all(d == 2 for d in deg.values() if d != 1) and loops == 0 and dup == 0:
        cls = 'path'
    elif lcomps == 1 and len(nodes) >= 3 and \
            all(d == 2 for d in deg.values()) and loops == 0 and dup == 0:
        cls = 'cycle'
    else:
        cls = 'other'
    comps = sorted(vertex_components.get(v, set()))
    comp = comps[0] if len(comps) == 1 else ''
    if len(comps) == 1:
        unique += 1
        per_component[comp].append(v)
    info[v] = (kind, cls, len(nodes), len(edges), dist, loops, dup, lcomps)
    expected_vertex[str(v)] = {
        'vertex': str(v), 'component_index': str(comp),
        'link_kind': kind, 'classification': cls,
        'link_vertex_count': str(len(nodes)),
        'link_edge_count': str(len(edges)),
        'degree0_vertices': str(dist[0]),
        'degree1_vertices': str(dist[1]),
        'degree2_vertices': str(dist[2]),
        'degree3plus_vertices': str(sum(c for d, c in dist.items() if d >= 3)),
        'degree_distribution': ';'.join(f'{d}:{dist[d]}' for d in sorted(dist)),
        'degree_sum': str(sum(deg.values())),
        'self_loops': str(loops), 'duplicate_edges': str(dup),
        'link_component_count': str(lcomps),
    }

expected_component = {}
for comp in sorted(component_face_count):
    vs = per_component[comp]
    dist = Counter()
    for v in vs:
        dist.update(info[v][4])
    kinds = Counter(info[v][0] for v in vs)
    classes = Counter(info[v][1] for v in vs)
    link_vertices = sum(info[v][2] for v in vs)
    link_edges = sum(info[v][3] for v in vs)
    degree_sum = sum(d * c for d, c in dist.items())
    expected_component[str(comp)] = {
        'component_index': str(comp),
        'face_count': str(component_face_count[comp]),
        'mesh_vertex_count': str(len(vs)),
        'link_vertex_total': str(link_vertices),
        'link_edge_total': str(link_edges),
        'degree0_vertices': str(dist[0]),
        'degree1_vertices': str(dist[1]),
        'degree2_vertices': str(dist[2]),
        'degree3plus_vertices': str(sum(c for d, c in dist.items() if d >= 3)),
        'degree_distribution': ';'.join(f'{d}:{dist[d]}' for d in sorted(dist)),
        'degree_sum': str(degree_sum),
        'degree_sum_minus_2edges': str(degree_sum - 2 * link_edges),
        'open_vertices': str(kinds['open']),
        'closed_vertices': str(kinds['closed']),
        'path_vertices': str(classes['path']),
        'cycle_vertices': str(classes['cycle']),
        'other_vertices': str(classes['other']),
        'self_loops': str(sum(info[v][5] for v in vs)),
        'duplicate_edges': str(sum(info[v][6] for v in vs)),
        'link_component_total': str(sum(info[v][7] for v in vs)),
    }

all_dist = Counter()
for v in info:
    all_dist.update(info[v][4])
kinds_all = Counter(info[v][0] for v in info)
classes_all = Counter(info[v][1] for v in info)
expected_summary = {
    'face_graph_components': str(len(components)),
    'checked_faces': str(sum(len(c) for c in components)),
    'mesh_vertices': str(len(info)),
    'unique_assignment_vertices': str(unique),
    'link_vertex_total': str(sum(info[v][2] for v in info)),
    'link_edge_total': str(sum(info[v][3] for v in info)),
    'degree0_vertices': str(all_dist[0]),
    'degree1_vertices': str(all_dist[1]),
    'degree2_vertices': str(all_dist[2]),
    'degree3plus_vertices': str(sum(c for d, c in all_dist.items() if d >= 3)),
    'degree_distribution': ';'.join(f'{d}:{all_dist[d]}' for d in sorted(all_dist)),
    'degree_sum': str(sum(d * c for d, c in all_dist.items())),
    'degree_sum_minus_2edges': str(
        sum(d * c for d, c in all_dist.items())
        - 2 * sum(info[v][3] for v in info)),
    'open_vertices': str(kinds_all['open']),
    'closed_vertices': str(kinds_all['closed']),
    'path_vertices': str(classes_all['path']),
    'cycle_vertices': str(classes_all['cycle']),
    'other_vertices': str(classes_all['other']),
    'self_loops': str(sum(info[v][5] for v in info)),
    'duplicate_edges': str(sum(info[v][6] for v in info)),
    'link_component_total': str(sum(info[v][7] for v in info)),
    'component_mesh_vertex_total': str(
        sum(int(r['mesh_vertex_count']) for r in expected_component.values())),
    'component_link_vertex_total': str(
        sum(int(r['link_vertex_total']) for r in expected_component.values())),
    'component_link_edge_total': str(
        sum(int(r['link_edge_total']) for r in expected_component.values())),
    'component_degree0_total': str(
        sum(int(r['degree0_vertices']) for r in expected_component.values())),
    'component_degree1_total': str(
        sum(int(r['degree1_vertices']) for r in expected_component.values())),
    'component_degree2_total': str(
        sum(int(r['degree2_vertices']) for r in expected_component.values())),
    'component_degree3plus_total': str(
        sum(int(r['degree3plus_vertices']) for r in expected_component.values())),
    'component_degree_sum_total': str(
        sum(int(r['degree_sum']) for r in expected_component.values())),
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
    print(f'{name} missing={missing} extra={extra} '
          f'mismatches={mismatches} duplicates={dups}')
    return missing + extra + mismatches + dups


total = set_mismatches
total += compare('vertex', expected_vertex,
                 'priority412-vertex-link-degree.csv', 'vertex')
total += compare('components', expected_component,
                 'priority412-component-link-degree.csv', 'component_index')
actual_summary = {}
sdups = 0
with open('priority412-component-link-degree-summary.csv', newline='') as f:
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
