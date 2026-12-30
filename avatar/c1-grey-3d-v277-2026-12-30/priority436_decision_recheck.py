import csv
from fractions import Fraction
def rows(f):
    with open(f,newline='') as fh: return list(csv.DictReader(fh))
paths=rows('priority435-decision-paths.csv')
assert len(paths)==7
out=[]
for r in paths:
    ok=[]
    for col in ('midpoint_bary_face1','midpoint_bary_face2'):
        vals=[Fraction(x) for x in r[col].split(';')]
        assert len(vals)==3 and all(v>0 for v in vals) and sum(vals)==1, (col,vals)
        ok.append('positive_sum1')
    tests=r['main_edge_test_results'].split(';')
    assert len(tests)==6 and all(t in ('touch','none') for t in tests)
    assert r['main_label']=='touching_only' and r['checker_label']=='proper_crossing'
    out.append([r['pair_no'],r['face1'],r['face2'],';'.join(ok),'6_tests_touch_none','verified'])
with open('priority436-decision-recheck.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['pair_no','face1','face2','midpoint_barycentric','main_edge_tests','status']); w.writerows(out)
print('decision recheck verified 7')
