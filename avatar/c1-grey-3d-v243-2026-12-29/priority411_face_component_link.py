import csv
from collections import Counter, defaultdict

# Main inspection: existing face-graph components (v199) + existing link graph (v212).
# Vertex-to-face membership comes from the checked face records CSV.
face_component = {}
component_faces = {}
with open('priority409-face-graph-components.csv', newline='') as f:
    for row in csv.DictReader(f):
        idx = int(row['component_index'])
        faces = [int(x) for x in row['face_list'].split(';') if x]
        component_faces[idx] = faces
        for face in faces:
            face_component[face] = idx

vertex_components = defaultdict(set)
vertex_face_count = Counter()
with open('priority409-obj-face-records.csv', newline='') as f:
    for row in csv.DictReader(f):
        face = int(row['obj_face'])
        comp = face_component.get(face)
        for v in [int(x) for x in row['vertex_indices'].split(';') if x]:
            vertex_face_count[v] += 1
            if comp is not None:
                vertex_components[v].add(comp)

link = {}
with open('priority410-link-graph.csv', newline='') as f:
    for row in csv.DictReader(f):
        link[int(row['vertex'])] = row
classification = {}
with open('priority410-link-graph-classification.csv', newline='') as f:
    for row in csv.DictReader(f):
        classification[int(row['vertex'])] = row['classification']

vertices = sorted(link)
assignment_rows = []
per_component = {idx: [] for idx in sorted(component_faces)}
status_counts = Counter()
for v in vertices:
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
    assignment_rows.append({
        'vertex': v,
        'component_index': comp_value,
        'assignment_status': status,
        'component_indices': ';'.join(map(str, comps)),
        'checked_face_count': vertex_face_count[v],
        'link_kind': link[v]['link_kind'],
        'classification': classification[v],
        'link_vertex_count': link[v]['link_vertex_count'],
        'link_edge_count': link[v]['link_edge_count'],
        'link_component_count': link[v]['component_count'],
    })

with open('priority411-vertex-face-component.csv', 'w', newline='') as f:
    fields = ['vertex', 'component_index', 'assignment_status', 'component_indices',
              'checked_face_count', 'link_kind', 'classification',
              'link_vertex_count', 'link_edge_count', 'link_component_count']
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(assignment_rows)

component_rows = []
for idx in sorted(component_faces):
    vs = per_component[idx]
    kinds = Counter(link[v]['link_kind'] for v in vs)
    classes = Counter(classification[v] for v in vs)
    component_rows.append({
        'component_index': idx,
        'face_count': len(component_faces[idx]),
        'vertex_count': len(vs),
        'open_vertices': kinds['open'],
        'closed_vertices': kinds['closed'],
        'path_vertices': classes['path'],
        'cycle_vertices': classes['cycle'],
        'other_vertices': classes['other'],
        'link_vertex_total': sum(int(link[v]['link_vertex_count']) for v in vs),
        'link_edge_total': sum(int(link[v]['link_edge_count']) for v in vs),
        'link_component_total': sum(int(link[v]['component_count']) for v in vs),
    })

with open('priority411-face-component-link.csv', 'w', newline='') as f:
    fields = ['component_index', 'face_count', 'vertex_count', 'open_vertices',
              'closed_vertices', 'path_vertices', 'cycle_vertices', 'other_vertices',
              'link_vertex_total', 'link_edge_total', 'link_component_total']
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(component_rows)

kinds_all = Counter(link[v]['link_kind'] for v in vertices)
classes_all = Counter(classification[v] for v in vertices)
summary = [
    ('face_graph_components', len(component_faces)),
    ('checked_faces', sum(len(v) for v in component_faces.values())),
    ('vertices', len(vertices)),
    ('unique_assignment_vertices', status_counts['unique']),
    ('no_assignment_vertices', status_counts['none']),
    ('multiple_assignment_vertices', status_counts['multiple']),
    ('component_vertex_total', sum(r['vertex_count'] for r in component_rows)),
    ('open_vertices', kinds_all['open']),
    ('closed_vertices', kinds_all['closed']),
    ('path_vertices', classes_all['path']),
    ('cycle_vertices', classes_all['cycle']),
    ('other_vertices', classes_all['other']),
    ('link_vertex_total', sum(int(link[v]['link_vertex_count']) for v in vertices)),
    ('link_edge_total', sum(int(link[v]['link_edge_count']) for v in vertices)),
    ('link_component_total', sum(int(link[v]['component_count']) for v in vertices)),
    ('component_open_total', sum(r['open_vertices'] for r in component_rows)),
    ('component_closed_total', sum(r['closed_vertices'] for r in component_rows)),
    ('component_path_total', sum(r['path_vertices'] for r in component_rows)),
    ('component_cycle_total', sum(r['cycle_vertices'] for r in component_rows)),
    ('component_other_total', sum(r['other_vertices'] for r in component_rows)),
    ('component_link_vertex_total', sum(r['link_vertex_total'] for r in component_rows)),
    ('component_link_edge_total', sum(r['link_edge_total'] for r in component_rows)),
    ('component_link_component_total', sum(r['link_component_total'] for r in component_rows)),
]
with open('priority411-face-component-link-summary.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['metric', 'value'])
    w.writerows(summary)
print(summary)
