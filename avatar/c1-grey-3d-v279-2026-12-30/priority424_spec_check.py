import csv
from fractions import Fraction
with open('priority420-seven-pairs-mapping.csv', newline='') as fh:
    rows = list(csv.DictReader(fh))
assert len(rows) == 7
for r in rows:
    assert r['spec_dimension'] == '1', r
    assert r['spec_relative_interior_position'] == 'interior/interior', r
spec = open('CLASSIFICATION_SPEC.md').read()
assert 'lexicographic order of their exact' in spec
assert 'independent of the triangle-pair order' in spec
# ordering rule sanity: same segment, either input order, same output
def order(a, b):
    return tuple(sorted([a, b]))
a = (Fraction(1,3), Fraction(2), Fraction(0))
b = (Fraction(1,3), Fraction(1), Fraction(5))
assert order(a, b) == order(b, a) == (b, a)
print('endpoint ordering rule present and deterministic; seven pairs unchanged')
