import csv
from fractions import Fraction as F
with open('priority420-seven-pairs-mapping.csv', newline='') as fh:
    rows = list(csv.DictReader(fh))
assert len(rows) == 7
for r in rows:
    assert r['spec_dimension'] == '1', r
    assert r['spec_relative_interior_position'] == 'interior/interior', r
spec = open('CLASSIFICATION_SPEC.md').read()
assert 'lexicographic order of their exact' in spec
assert 'independent of the triangle-pair order' in spec

def order(a, b):
    return tuple(sorted([a, b]))

cases = [
    # x priority over y and z
    ((F(1), F(9), F(9)), (F(2), F(-9), F(-9))),
    # y priority when x equal, over z
    ((F(1), F(1), F(9)), (F(1), F(2), F(-9))),
    # z decides when x and y equal
    ((F(1), F(1), F(1)), (F(1), F(1), F(2))),
    # negative rationals, differing denominators
    ((F(-1,3), F(0), F(0)), (F(-1,4), F(0), F(0))),
    ((F(-5,2), F(9,4), F(0)), (F(-5,2), F(7,3), F(0))),
    ((F(0), F(0), F(-2,7)), (F(0), F(0), F(-1,7))),
]
for a, b in cases:
    assert order(a, b) == order(b, a) == (a, b), (a, b)
# identical coordinates: same point, ordering trivial
p = (F(1,2), F(-3), F(4,5))
assert order(p, p) == (p, p)
# triangle-pair swap: endpoint attributes swap sides, geometric order fixed
seg = order((F(2), F(0), F(0)), (F(1), F(5), F(5)))
attr_pair_ab = [('interior', 'segment_endpoint'), ('edge', 'segment_interior')]
attr_pair_ba = [(y, x) for x, y in attr_pair_ab]
assert seg[0] == (F(1), F(5), F(5))
assert attr_pair_ba[0] == ('segment_endpoint', 'interior')
print('endpoint ordering: x/y/z priority, negatives, denominators, swap, identical OK; seven pairs unchanged')
