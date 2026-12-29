import csv

POSITION = [
    {'dimension': -1, 'relative_interior_position': 'empty',
     'definition': 'no common point', 'endpoint_attribute': 'none'},
    {'dimension': 0, 'relative_interior_position': 'point',
     'definition': 'single common point; position per triangle recorded',
     'endpoint_attribute': 'interior/edge/vertex per triangle'},
    {'dimension': 1, 'relative_interior_position': 'interior/interior',
     'definition': 'positive-length segment, relative interior in both interiors',
     'endpoint_attribute': 'interior/edge/vertex per endpoint per triangle'},
    {'dimension': 1, 'relative_interior_position': 'interior/boundary',
     'definition': 'positive-length segment, relative interior in one interior and on the other boundary',
     'endpoint_attribute': 'interior/edge/vertex per endpoint per triangle'},
    {'dimension': 1, 'relative_interior_position': 'boundary/boundary',
     'definition': 'positive-length segment, relative interior on both boundaries',
     'endpoint_attribute': 'interior/edge/vertex per endpoint per triangle'},
    {'dimension': 2, 'relative_interior_position': 'area',
     'definition': 'positive-area overlap, coplanar',
     'endpoint_attribute': 'overlap polygon vertices'},
]

CORRESPONDENCE = [
    {'spec_class': 'dimension -1', 'main_classifier': 'no_intersection',
     'checker': 'no_intersection', 'note': 'agreement'},
    {'spec_class': 'dimension 0', 'main_classifier': 'touching_only',
     'checker': 'touching_only', 'note': 'position attribute not in label'},
    {'spec_class': 'dimension 1 interior/interior, an edge pierces an interior',
     'main_classifier': 'proper_crossing', 'checker': 'proper_crossing',
     'note': 'agreement'},
    {'spec_class': 'dimension 1 interior/interior, all endpoints on boundaries',
     'main_classifier': 'touching_only', 'checker': 'proper_crossing',
     'note': 'the seven v223 pairs; main criterion is edge piercing, checker criterion is midpoint interior in both'},
    {'spec_class': 'dimension 1 interior/boundary',
     'main_classifier': 'touching_only', 'checker': 'touching_only',
     'note': 'not distinguished by either label'},
    {'spec_class': 'dimension 1 boundary/boundary',
     'main_classifier': 'touching_only', 'checker': 'touching_only',
     'note': 'not distinguished by either label'},
    {'spec_class': 'dimension 2', 'main_classifier': 'coplanar_overlap',
     'checker': 'coplanar_overlap', 'note': 'agreement'},
]

def run():
    with open('priority419-third-path.csv', newline='') as fh:
        third = list(csv.DictReader(fh))
    with open('priority419-classifier-paths.csv', newline='') as fh:
        paths = {r['case']: r for r in csv.DictReader(fh)}
    seven = []
    for r in third:
        p = paths[r['case']]
        seven.append({
            'case': r['case'], 'face1': r['face1'], 'face2': r['face2'],
            'spec_dimension': r['common_dimension'],
            'spec_relative_interior_position':
                r['midpoint_position_tri1'] + '/' + r['midpoint_position_tri2'],
            'length_positive': r['length_positive'],
            'endpoint1_positions': r['endpoint1_position_tri1'] + '/' + r['endpoint1_position_tri2'],
            'endpoint2_positions': r['endpoint2_position_tri1'] + '/' + r['endpoint2_position_tri2'],
            'main_label': p['main_relation'], 'checker_label': p['checker_relation']})
        print(seven[-1]['case'], seven[-1]['spec_dimension'],
              seven[-1]['spec_relative_interior_position'])
    for fn, rows in [('priority420-position-table.csv', POSITION),
                     ('priority420-classifier-correspondence.csv', CORRESPONDENCE),
                     ('priority420-seven-pairs-mapping.csv', seven)]:
        with open(fn, 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)

if __name__ == '__main__':
    run()
