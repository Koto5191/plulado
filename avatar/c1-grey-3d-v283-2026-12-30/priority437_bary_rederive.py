import csv, re
from fractions import Fraction

verts=[]; faces=[]
for line in open('c1-grey-3d-v283.obj'):
    p=line.split()
    if not p: continue
    if p[0]=='v': verts.append(tuple(Fraction(x) for x in p[1:4]))
    elif p[0]=='f': faces.append(tuple(int(x.split('/')[0]) for x in p[1:4]))

def pt(s):
    return tuple(Fraction(x) for x in s.strip('()').split(','))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def bary(p,t):
    u,v,w=sub(t[1],t[0]),sub(t[2],t[0]),sub(p,t[0])
    a,b,c=dot(u,u),dot(u,v),dot(v,v)
    d,e=dot(w,u),dot(w,v)
    det=a*c-b*b
    assert det!=0
    y=(d*c-e*b)/det; z=(e*a-d*b)/det
    return (1-y-z,y,z)

geo=list(csv.DictReader(open('priority418-seven-pairs-geometry.csv')))
saved=list(csv.DictReader(open('priority435-decision-paths.csv')))
assert len(geo)==7 and len(saved)==7
out=[]
for g,s in zip(geo,saved):
    assert g['face1']==s['face1'] and g['face2']==s['face2']
    e1,e2,mid=pt(g['overlap_endpoint1']),pt(g['overlap_endpoint2']),pt(g['overlap_midpoint'])
    # geometry coordinates are scaled by 1,000,000; midpoint must equal endpoint average exactly
    assert mid==tuple((x+y)/2 for x,y in zip(e1,e2))
    mid_unscaled=tuple(x/1000000 for x in mid)
    row={'pair_no':g['pair_no'],'face1':g['face1'],'face2':g['face2'],'midpoint':g['overlap_midpoint']}
    for label,face,savedkey in [('face1',int(g['face1']),'midpoint_bary_face1'),('face2',int(g['face2']),'midpoint_bary_face2')]:
        idx=faces[face]
        assert ';'.join(str(i-1) for i in idx)==g[label+'_vertices']
        tri=tuple(verts[i-1] for i in idx)
        b=bary(mid_unscaled,tri)
        assert all(x>0 for x in b) and sum(b)==1
        savedb=tuple(Fraction(x) for x in s[savedkey].split(';'))
        assert b==savedb, (g['pair_no'],label,b,savedb)
        row['rederived_bary_'+label]=';'.join(str(x) for x in b)
        row['saved_bary_'+label]=s[savedkey]
        row['match_'+label]='exact'
    row['status']='verified'
    out.append(row)
with open('priority437-bary-rederive.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print('bary rederive verified 7 pairs, 14 sets exact match')
