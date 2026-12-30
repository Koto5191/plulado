import csv
with open('priority420-seven-pairs-mapping.csv', newline='') as fh:
    rows = list(csv.DictReader(fh))
assert len(rows) == 7
for r in rows:
    assert r['spec_dimension'] == '1', r
    assert r['spec_relative_interior_position'] == 'interior/interior', r
spec = open('CLASSIFICATION_SPEC.md').read()
for term in ['segment_interior/interior', 'segment_endpoint',
             'ordered pair following the triangle order']:
    assert term in spec, term
print('endpoint attribute system present; seven pairs unchanged')
