import csv
from collections import Counter, defaultdict

# Main inspection: v214 vertex assignment + v212 link graph data.
assignment = {}
with open('priority411-vertex-face-component.csv', newline='') as f:
    for row in csv.DictReader(f):
        assignment[int(row['vertex'])] = row
component_faces = {}
with open('priority411-face-component-link.csv', newline='') as f:
    for row in csv.DictReader(f):
        component_faces[int(row['component_index'])] = int(row['face_count'])
link = {}
with open('priority410-link-graph.csv', newline='') as f:
    for row in csv.DictReader(f):
        link[int(row['vertex'])] = row
degree_dist = {}
with open('priority410-link-graph-degree.csv', newline='') as f:
    for row in csv.DictReader(f):
        dist = Counter()
        for part in row['degree_distribution'].split(';'):
            if part:
                d, c = part.split(':')
                dist[int(d)] += int(c)
        degree_dist[int(row['vertex'])] = dist
classification = {}
with open('priority410-link-graph-classification.csv', newline='') as f:
    for row in csv.DictReader(f):
        classification[int(row['vertex'])] = row['classification']

vertex_rows = []
per_component = defaultdict(list)
for v in sorted(assignment):
    comp = int(assignment[v]['component_index'])
    per_component[comp].append(v)
    dist = degree_dist[v]
    vertex_rows.append({
        'vertex': v,
        'component_index': comp,
        'link_kind': link[v]['link_kind'],
        'classification': classification[v],
        'link_vertex_count': int(link[v]['link_vertex_count']),
        'link_edge_count': int(link[v]['link_edge_count']),
        'degree0_vertices': dist[0],
        'degree1_vertices': dist[1],
        'degree2_vertices': dist[2],
        'degree3plus_vertices': sum(c for d, c in dist.items() if d >= 3),
        'degree_distribution': ';'.join(f'{d}:{dist[d]}' for d in sorted(dist)),
        'degree_sum': sum(d * c for d, c in dist.items()),
        'self_loops': int(link[v]['self_loops']),
        'duplicate_edges': int(link[v]['duplicate_edges']),
        'link_component_count': int(link[v]['component_count']),
    })

with open('priority412-vertex-link-degree.csv', 'w', newline='') as f:
    fields = list(vertex_rows[0].keys())
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(vertex_rows)

component_rows = []
for comp in sorted(component_faces):
    vs = per_component[comp]
    dist = Counter()
    for v in vs:
        dist.update(degree_dist[v])
    kinds = Counter(link[v]['link_kind'] for v in vs)
    classes = Counter(classification[v] for v in vs)
    link_vertices = sum(int(link[v]['link_vertex_count']) for v in vs)
    link_edges = sum(int(link[v]['link_edge_count']) for v in vs)
    degree_sum = sum(d * c for d, c in dist.items())
    component_rows.append({
        'component_index': comp,
        'face_count': component_faces[comp],
        'mesh_vertex_count': len(vs),
        'link_vertex_total': link_vertices,
        'link_edge_total': link_edges,
        'degree0_vertices': dist[0],
        'degree1_vertices': dist[1],
        'degree2_vertices': dist[2],
        'degree3plus_vertices': sum(c for d, c in dist.items() if d >= 3),
        'degree_distribution': ';'.join(f'{d}:{dist[d]}' for d in sorted(dist)),
        'degree_sum': degree_sum,
        'degree_sum_minus_2edges': degree_sum - 2 * link_edges,
        'open_vertices': kinds['open'],
        'closed_vertices': kinds['closed'],
        'path_vertices': classes['path'],
        'cycle_vertices': classes['cycle'],
        'other_vertices': classes['other'],
        'self_loops': sum(int(link[v]['self_loops']) for v in vs),
        'duplicate_edges': sum(int(link[v]['duplicate_edges']) for v in vs),
        'link_component_total': sum(int(link[v]['component_count']) for v in vs),
    })

with open('priority412-component-link-degree.csv', 'w', newline='') as f:
    fields = list(component_rows[0].keys())
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(component_rows)

all_dist = Counter()
for v in assignment:
    all_dist.update(degree_dist[v])
kinds_all = Counter(link[v]['link_kind'] for v in assignment)
classes_all = Counter(classification[v] for v in assignment)
summary = [
    ('face_graph_components', len(component_faces)),
    ('checked_faces', sum(component_faces.values())),
    ('mesh_vertices', len(assignment)),
    ('unique_assignment_vertices',
     sum(1 for r in assignment.values() if r['assignment_status'] == 'unique')),
    ('link_vertex_total', sum(int(link[v]['link_vertex_count']) for v in assignment)),
    ('link_edge_total', sum(int(link[v]['link_edge_count']) for v in assignment)),
    ('degree0_vertices', all_dist[0]),
    ('degree1_vertices', all_dist[1]),
    ('degree2_vertices', all_dist[2]),
    ('degree3plus_vertices', sum(c for d, c in all_dist.items() if d >= 3)),
    ('degree_distribution', ';'.join(f'{d}:{all_dist[d]}' for d in sorted(all_dist))),
    ('degree_sum', sum(d * c for d, c in all_dist.items())),
    ('degree_sum_minus_2edges',
     sum(d * c for d, c in all_dist.items())
     - 2 * sum(int(link[v]['link_edge_count']) for v in assignment)),
    ('open_vertices', kinds_all['open']),
    ('closed_vertices', kinds_all['closed']),
    ('path_vertices', classes_all['path']),
    ('cycle_vertices', classes_all['cycle']),
    ('other_vertices', classes_all['other']),
    ('self_loops', sum(int(link[v]['self_loops']) for v in assignment)),
    ('duplicate_edges', sum(int(link[v]['duplicate_edges']) for v in assignment)),
    ('link_component_total', sum(int(link[v]['component_count']) for v in assignment)),
    ('component_mesh_vertex_total', sum(r['mesh_vertex_count'] for r in component_rows)),
    ('component_link_vertex_total', sum(r['link_vertex_total'] for r in component_rows)),
    ('component_link_edge_total', sum(r['link_edge_total'] for r in component_rows)),
    ('component_degree0_total', sum(r['degree0_vertices'] for r in component_rows)),
    ('component_degree1_total', sum(r['degree1_vertices'] for r in component_rows)),
    ('component_degree2_total', sum(r['degree2_vertices'] for r in component_rows)),
    ('component_degree3plus_total', sum(r['degree3plus_vertices'] for r in component_rows)),
    ('component_degree_sum_total', sum(r['degree_sum'] for r in component_rows)),
]
with open('priority412-component-link-degree-summary.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['metric', 'value'])
    w.writerows(summary)
print(summary)
