import csv
from fractions import Fraction

def load(p):
    d={}
    for r in csv.DictReader(open(p)):
        assert r['pair_no'] not in d
        d[r['pair_no']]=r
    return d
def pt(s): return tuple(Fraction(x) for x in s.strip('()').split(','))

geo=load('priority418-seven-pairs-geometry.csv')
bary=load('priority437-bary-rederive.csv')
ends=load('priority438-endpoint-rederive.csv')
assert set(geo)==set(bary)==set(ends)=={str(i) for i in range(1,8)}
out=[]
for k in sorted(geo,key=int):
    g,b,e=geo[k],bary[k],ends[k]
    for f in ['pair_no','face1','face2']:
        assert g[f]==b[f]==e[f]
    saved_ends=sorted([tuple(x/1000000 for x in pt(g['overlap_endpoint1'])),
                       tuple(x/1000000 for x in pt(g['overlap_endpoint2']))])
    assert [pt(e['endpoint1']),pt(e['endpoint2'])]==saved_ends
    assert pt(e['midpoint'])==tuple(x/1000000 for x in pt(g['overlap_midpoint']))
    assert pt(e['midpoint'])==tuple(x/1000000 for x in pt(b['midpoint']))
    for label in ['face1','face2']:
        assert b['rederived_bary_'+label]==b['saved_bary_'+label]
        coeffs=[Fraction(x) for x in b['rederived_bary_'+label].split(';')]
        assert all(c>0 for c in coeffs) and sum(coeffs)==1
    out.append({'pair_no':k,'face1':g['face1'],'face2':g['face2'],
                'endpoints':'exact','midpoint':'exact',
                'bary_face1':'exact','bary_face2':'exact','status':'verified'})
with open('priority440-numeric-key-compare.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print('numeric key compare verified 7 pairs')
