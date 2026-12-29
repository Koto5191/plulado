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
SEG=lambda a,b:[a,b,a]
# realizable dimension-1 endpoint ordered-pair examples: combo, A, B
EXAMPLES=[
 ("interior/edge",T,[P(1,1,-2),P(1,1,2),P(5,1,2)]),
 ("interior/vertex",T,[P(1,1,0),P(3,1,-2),P(3,1,2)]),
 ("edge/interior",[P(1,1,-2),P(1,1,2),P(5,1,2)],T),
 ("vertex/interior",[P(1,1,0),P(3,1,-2),P(3,1,2)],T),
 ("edge/edge",[P(-1,1,0),P(5,0,0),P(0,4,2)],[P(-5,0,0),P(0,4,2),P(1,1,0)]),
 ("edge/vertex",T,[P(0,1,0),P(0,3,0),P(-4,1,0)]),
 ("vertex/edge",[P(0,1,0),P(0,3,0),P(-4,1,0)],T),
 ("vertex/vertex",T,[P(0,0,0),P(4,0,0),P(4,-4,0)]),
 ("interior/segment_endpoint",T,SEG(P(1,1,0),P(2,1,0))),
 ("edge/segment_endpoint",T,SEG(P(0,1,0),P(2,1,0))),
 ("vertex/segment_endpoint",T,SEG(P(0,0,0),P(2,1,0))),
 ("edge/segment_interior",T,SEG(P(1,1,0),P(5,1,0))),
 ("vertex/segment_interior",T,SEG(P(-1,-1,0),P(2,2,0))),
 ("segment_endpoint/interior",SEG(P(1,1,0),P(2,1,0)),T),
 ("segment_endpoint/edge",SEG(P(0,1,0),P(2,1,0)),T),
 ("segment_endpoint/vertex",SEG(P(0,0,0),P(2,1,0)),T),
 ("segment_interior/edge",SEG(P(1,1,0),P(5,1,0)),T),
 ("segment_interior/vertex",SEG(P(-1,-1,0),P(2,2,0)),T),
 ("segment_interior/segment_endpoint",SEG(P(0,1,0),P(4,1,0)),SEG(P(2,1,0),P(6,1,0))),
 ("segment_endpoint/segment_interior",SEG(P(2,1,0),P(6,1,0)),SEG(P(0,1,0),P(4,1,0))),
 ("segment_endpoint/segment_endpoint",SEG(P(0,1,0),P(4,1,0)),SEG(P(0,1,0),P(4,1,0))),
]
IMPOSSIBLE=["interior/interior","interior/segment_interior","segment_interior/interior","segment_interior/segment_interior"]
rows=[]
for combo,A,B in EXAMPLES:
    dim,pos,end=analyze(A,B)
    assert dim==1,(combo,dim,pos,end)
    assert combo in end.split(';'),(combo,end)
    rows.append([combo,'realizable',end])
for combo in IMPOSSIBLE:
    rows.append([combo,'impossible_by_geometry','endpoint interior-like on both sides would allow extension'])
assert len(rows)==25
with open('priority428-endpoint-combinations.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['endpoint_ordered_pair','status','evidence']); w.writerows(rows)
# dimension-0 position combinations
attrs=['interior','edge','vertex','segment_interior','segment_endpoint','point_itself']
imp0={('interior','interior'),('interior','segment_interior'),('segment_interior','interior')}
rows0=[]
for a in attrs:
    for b in attrs:
        rows0.append([a+'/'+b,'impossible_by_geometry' if (a,b) in imp0 else 'realizable_or_undecided'])
with open('priority428-dimension0-combinations.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['position_ordered_pair','status']); w.writerows(rows0)
with open('priority420-seven-pairs-mapping.csv',newline='') as fh:
    seven=list(csv.DictReader(fh))
assert len(seven)==7 and all(r['spec_dimension']=='1' for r in seven)
print('endpoint combinations 25: 21 realizable with coordinate examples, 4 impossible; dimension0 table 36; seven pairs unchanged')
