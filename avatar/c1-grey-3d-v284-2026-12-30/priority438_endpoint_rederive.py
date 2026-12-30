import csv
from fractions import Fraction

verts=[]; faces=[]
for line in open('c1-grey-3d-v284.obj'):
    p=line.split()
    if not p: continue
    if p[0]=='v': verts.append(tuple(Fraction(x) for x in p[1:4]))
    elif p[0]=='f': faces.append(tuple(int(x.split('/')[0]) for x in p[1:4]))

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def bary(p,t):
    u,v,w=sub(t[1],t[0]),sub(t[2],t[0]),sub(p,t[0])
    a,b,c=dot(u,u),dot(u,v),dot(v,v); d,e=dot(w,u),dot(w,v)
    det=a*c-b*b; y=(d*c-e*b)/det; z=(e*a-d*b)/det
    return (1-y-z,y,z)
def inside(p,t): return all(x>=0 for x in bary(p,t))
def pt(s): return tuple(Fraction(x) for x in s.strip('()').split(','))
def fmt(p): return '('+','.join(str(x) for x in p)+')'

geo=list(csv.DictReader(open('priority418-seven-pairs-geometry.csv')))
baryrec=list(csv.DictReader(open('priority437-bary-rederive.csv')))
assert len(geo)==7 and len(baryrec)==7
out=[]
for g,br in zip(geo,baryrec):
    tris=[]
    for label in ['face1','face2']:
        idx=faces[int(g[label])]
        assert ';'.join(str(i-1) for i in idx)==g[label+'_vertices']
        tris.append(tuple(verts[i-1] for i in idx))
    cand=set()
    for ti in range(2):
        t,other=tris[ti],tris[1-ti]
        n=cross(sub(other[1],other[0]),sub(other[2],other[0]))
        for i in range(3):
            a,b=t[i],t[(i+1)%3]
            da,db=dot(n,sub(a,other[0])),dot(n,sub(b,other[0]))
            if da==0 and inside(a,other): cand.add(a)
            if (da<0)!=(db<0) and da!=0 and db!=0:
                s=da/(da-db)
                p=tuple(a[k]+s*(b[k]-a[k]) for k in range(3))
                if inside(p,t) and inside(p,other): cand.add(p)
    ends=sorted(cand)
    assert len(ends)==2, (g['pair_no'],ends)
    saved=sorted([tuple(x/1000000 for x in pt(g['overlap_endpoint1'])),
                  tuple(x/1000000 for x in pt(g['overlap_endpoint2']))])
    assert ends==saved, (g['pair_no'],ends,saved)
    mid=tuple((ends[0][k]+ends[1][k])/2 for k in range(3))
    assert mid==tuple(x/1000000 for x in pt(g['overlap_midpoint']))
    for label,t in zip(['face1','face2'],tris):
        b=bary(mid,t)
        assert ';'.join(str(x) for x in b)==br['rederived_bary_'+label]
    out.append({'pair_no':g['pair_no'],'face1':g['face1'],'face2':g['face2'],
                'endpoint1':fmt(ends[0]),'endpoint2':fmt(ends[1]),'midpoint':fmt(mid),
                'endpoints_match':'exact','midpoint_match':'exact','bary_match':'exact','status':'verified'})
with open('priority438-endpoint-rederive.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print('endpoint rederive verified 7 pairs')
