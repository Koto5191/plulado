import csv
with open('priority420-seven-pairs-mapping.csv', newline='') as fh:
    rows = list(csv.DictReader(fh))
assert len(rows) == 7
for r in rows:
    assert r['spec_dimension'] == '1', r
    assert r['spec_relative_interior_position'] == 'interior/interior', r
spec = open('CLASSIFICATION_SPEC.md').read()
for term in ['segment_interior', 'segment_endpoint', 'point_itself',
             'both triangles to be', 'unsigned area']:
    assert term in spec, term
print('spec terms present; seven pairs unchanged dimension 1 interior/interior')
