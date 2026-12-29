import csv
from fractions import Fraction as F
def P(*a): return tuple(F(x) for x in a)
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mul(a,s): return tuple(x*s for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def kind(t):
    if t[0]==t[1]==t[2]: return 'point'
    return 'segment' if cross(sub(t[1],t[0]),sub(t[2],t[0]))==(0,0,0) else 'nondeg'
def extremes(t):
    return max(((dot(sub(x,y),sub(x,y)),x,y) for x in set(t) for y in set(t)))[1:]
def position(p,t):
    k=kind(t)
    if k=='point': return 'point_itself' if p==t[0] else None
    if k=='segment':
        a,b=extremes(t); d=sub(b,a); s=dot(sub(p,a),d)/dot(d,d)
        if add(a,mul(d,s))!=p or s<0 or s>1: return None
        return 'segment_endpoint' if s in (0,1) else 'segment_interior'
    n=cross(sub(t[1],t[0]),sub(t[2],t[0]))
    if dot(n,sub(p,t[0]))!=0: return None
    v0,v1,v2=sub(t[1],t[0]),sub(t[2],t[0]),sub(p,t[0])
    d00,d01,d11=dot(v0,v0),dot(v0,v1),dot(v1,v1); den=d00*d11-d01*d01
    v=(d11*dot(v2,v0)-d01*dot(v2,v1))/den; w=(d00*dot(v2,v1)-d01*dot(v2,v0))/den
    bc=(1-v-w,v,w)
    if any(x<0 for x in bc): return None
    z=sum(x==0 for x in bc)
    return 'interior' if z==0 else ('edge' if z==1 else 'vertex')
def inside(p,t): return position(p,t) is not None
def seg_plane(a,b,t):
    n=cross(sub(t[1],t[0]),sub(t[2],t[0])); d=sub(b,a); den=dot(n,d)
    if den==0: return []
    s=dot(n,sub(t[0],a))/den
    return [add(a,mul(d,s))] if 0<=s<=1 else []
def seg_seg(a,b,c,d):
    # solve a+s(b-a)=c+t(d-c) using two independent coordinates
    u,v=sub(b,a),sub(d,c); out=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        det=u[i]*(-v[j])-u[j]*(-v[i])
        if det==0: continue
        rhs=sub(c,a)
        s=(rhs[i]*(-v[j])-rhs[j]*(-v[i]))/det
        t=(u[i]*rhs[j]-u[j]*rhs[i])/det
        if 0<=s<=1 and 0<=t<=1 and add(a,mul(u,s))==add(c,mul(v,t)):
            out.append(add(a,mul(u,s)))
        break
    return out
def analyze(A,B):
    cand=[p for p in A+B if inside(p,A) and inside(p,B)]
    for t,u in [(A,B),(B,A)]:
        for i in range(3):
            if kind(u)=='nondeg': cand+=seg_plane(t[i],t[(i+1)%3],u)
    for i in range(3):
        for j in range(3):
            cand+=seg_seg(A[i],A[(i+1)%3],B[j],B[(j+1)%3])
    pts=sorted({p for p in cand if inside(p,A) and inside(p,B)})
    if not pts: return -1,'none','none'
    rows=[list(sub(p,pts[0])) for p in pts[1:]]; r=0
    for col in range(3):
        piv=next((i for i in range(r,len(rows)) if rows[i][col]!=0),None)
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]; pv=rows[r][col]
        rows[r]=[x/pv for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][col]!=0:
                f=rows[i][col]; rows[i]=[x-f*y for x,y in zip(rows[i],rows[r])]
        r+=1
    if r==0: return 0,f"{position(pts[0],A)}/{position(pts[0],B)}",'none'
    if r==1:
        d=next(sub(p,pts[0]) for p in pts if p!=pts[0])
        proj=sorted(pts,key=lambda p:dot(p,d)); e1,e2=sorted([proj[0],proj[-1]])
        mid=mul(add(e1,e2),F(1,2))
        mp=lambda t: 'boundary' if position(mid,t) in ('edge','vertex') else position(mid,t)
        return 1,f"{mp(A)}/{mp(B)}",f"{position(e1,A)}/{position(e1,B)};{position(e2,A)}/{position(e2,B)}"
    return 2,'area','none'

T=[P(0,0,0),P(4,0,0),P(0,4,0)]
# id, A, B, expected dim, position, endpoints, status
CASES=[
 ("C01",T,[P(6,0,0),P(10,0,0),P(6,4,0)],-1,"none","none","determined"),
 ("C02",T,[P(0,0,0),P(-4,0,0),P(0,-4,0)],0,"vertex/vertex","none","determined"),
 ("C03",T,[P(2,0,0),P(4,-4,0),P(0,-4,0)],0,"edge/vertex","none","determined"),
 ("C04",T,[P(1,1,-2),P(1,1,2),P(5,1,2)],1,"interior/interior","interior/edge;edge/edge","determined"),
 ("C05",[P(-1,1,0),P(5,0,0),P(0,4,2)],[P(-5,0,0),P(0,4,2),P(1,1,0)],1,"interior/interior","edge/edge;vertex/vertex","determined"),
 ("C06",T,[P(0,1,0),P(0,3,0),P(-4,1,0)],1,"boundary/boundary","edge/vertex;edge/vertex","determined"),
 ("C07",T,[P(0,0,0),P(4,0,0),P(4,-4,0)],1,"boundary/boundary","vertex/vertex;vertex/vertex","determined"),
 ("C08",T,[P(1,1,0),P(5,1,0),P(1,5,0)],2,"area","none","determined"),
 ("C09",T,[P(1,1,0),P(2,1,0),P(1,2,0)],2,"area","none","determined"),
 ("C10",[P(6,1,0),P(8,1,0),P(6,1,0)],T,-1,"none","none","determined"),
 ("C11",[P(1,1,-2),P(1,1,2),P(1,1,-2)],T,0,"segment_interior/interior","none","determined"),
 ("C12",[P(2,0,0),P(2,-3,0),P(2,0,0)],T,0,"segment_endpoint/edge","none","determined"),
 ("C13",[P(1,1,0),P(2,1,0),P(1,1,0)],T,1,"segment_interior/interior","segment_endpoint/interior;segment_endpoint/interior","determined"),
 ("C14",[P(1,1,0),P(5,1,0),P(1,1,0)],T,1,"segment_interior/interior","segment_endpoint/interior;segment_interior/edge","determined"),
 ("C15",[P(0,1,0),P(0,3,0),P(0,1,0)],T,1,"segment_interior/boundary","segment_endpoint/edge;segment_endpoint/edge","determined"),
 ("C16",[P(0,1,0),P(4,1,0),P(0,1,0)],[P(2,-1,0),P(2,3,0),P(2,-1,0)],0,"segment_interior/segment_interior","none","determined"),
 ("C17",[P(0,1,0),P(4,1,0),P(0,1,0)],[P(2,1,0),P(6,1,0),P(2,1,0)],1,"segment_interior/segment_interior","segment_interior/segment_endpoint;segment_endpoint/segment_interior","determined"),
 ("C18",[P(0,1,0),P(1,1,0),P(0,1,0)],[P(3,1,0),P(4,1,0),P(3,1,0)],-1,"none","none","determined"),
 ("C19",[P(1,1,0)]*3,T,0,"point_itself/interior","none","determined"),
 ("C20",[P(2,1,0)]*3,[P(0,1,0),P(4,1,0),P(0,1,0)],0,"point_itself/segment_interior","none","determined"),
 ("C21",[P(1,1,0)]*3,[P(1,1,0)]*3,0,"point_itself/point_itself","none","determined"),
 ("C22",T,T,1,"interior/interior","identical_endpoints","impossible_by_spec"),
 ("C23",[P(1,1,0)]*3,T,1,"point_itself/interior","point_itself/interior","impossible_by_spec"),
 ("C24",[P(1,1,0),P(2,1,0),P(1,1,0)],T,2,"area","none","impossible_by_spec"),
 ("C25",T,[P(1,1,0),P(1,1,4),P(5,1,4)],0,"interior/vertex","none","determined"),
 ("C26",[P(0,1,0),P(2,1,0),P(0,1,0)],[P(2,1,0),P(2,3,0),P(2,1,0)],0,"segment_endpoint/segment_endpoint","none","determined"),
]
def fmt(t): return ';'.join(','.join(str(x) for x in p) for p in t)
rows=[]
for cid,A,B,dim,pos,end,status in CASES:
    if status=='determined':
        got=analyze(A,B)
        assert got==(dim,pos,end),(cid,got,(dim,pos,end))
    rows.append([cid,fmt(A),fmt(B),dim,pos,end,status])
with open('priority427-coverage-coordinates.csv','w',newline='') as fh:
    w=csv.writer(fh)
    w.writerow(['case_id','triangle_A','triangle_B','expected_dimension','expected_position','expected_endpoint_attributes','specification_status'])
    w.writerows(rows)
with open('priority420-seven-pairs-mapping.csv',newline='') as fh:
    seven=list(csv.DictReader(fh))
assert len(seven)==7 and all(r['spec_dimension']=='1' and r['spec_relative_interior_position']=='interior/interior' for r in seven)
print('26 cases with rational coordinates recomputed independently; C25 non-coplanar; seven pairs unchanged')
