import csv
from fractions import Fraction

def load(p):
    d={}
    for r in csv.DictReader(open(p)):
        assert r['pair_no'] not in d
        d[r['pair_no']]=r
    return d

geo=load('priority418-seven-pairs-geometry.csv')
bary=load('priority437-bary-rederive.csv')
ends=load('priority438-endpoint-rederive.csv')
assert set(geo)==set(bary)==set(ends)=={str(i) for i in range(1,8)}
out=[]
for k in sorted(geo,key=int):
    g,b,e=geo[k],bary[k],ends[k]
    for f in ['pair_no','face1','face2']:
        assert g[f]==b[f]==e[f]
    assert e['bary_match']=='exact' and e['endpoints_match']=='exact' and e['midpoint_match']=='exact'
    for label in ['face1','face2']:
        assert b['rederived_bary_'+label]==b['saved_bary_'+label]
        assert b['match_'+label]=='exact'
        coeffs=[Fraction(x) for x in b['rederived_bary_'+label].split(';')]
        assert all(c>0 for c in coeffs) and sum(coeffs)==1
    out.append({'pair_no':k,'face1':g['face1'],'face2':g['face2'],
                'bary_match_face1':'exact','bary_match_face2':'exact',
                'endpoint_bary_match':'exact','status':'verified'})
with open('priority441-bary-match-check.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print('bary match check verified 7 pairs both triangles')
