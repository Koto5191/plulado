import csv

def load(p):
    rows=list(csv.DictReader(open(p)))
    d={}
    for r in rows:
        k=r['pair_no']
        assert k not in d, ('duplicate',p,k)
        d[k]=r
    return d

geo=load('priority418-seven-pairs-geometry.csv')
bary=load('priority437-bary-rederive.csv')
ends=load('priority438-endpoint-rederive.csv')
assert set(geo)==set(bary)==set(ends)=={str(i) for i in range(1,8)}
out=[]
for k in sorted(geo,key=int):
    g,b,e=geo[k],bary[k],ends[k]
    for f in ['pair_no','face1','face2']:
        assert g[f]==b[f]==e[f], (k,f,g[f],b[f],e[f])
    assert e['status']=='verified' and b['status']=='verified'
    out.append({'pair_no':k,'face1':g['face1'],'face2':g['face2'],
                'key_match':'exact','endpoint_status':e['status'],
                'bary_status':b['status'],'status':'verified'})
with open('priority439-key-match.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print('key match verified 7 pairs')
