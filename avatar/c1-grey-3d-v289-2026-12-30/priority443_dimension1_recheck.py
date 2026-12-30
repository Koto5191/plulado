import csv
from fractions import Fraction as Fr
def vsub(a,b): return tuple(x-y for x,y in zip(a,b))
def vadd(a,b): return tuple(x+y for x,y in zip(a,b))
def vmul(a,s): return tuple(x*s for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def P(x,y,z): return (Fr(x),Fr(y),Fr(z))
def fmt(p): return "("+",".join(str(c) for c in p)+")"
def tri_kind(t):
    if t[0]==t[1]==t[2]: return "point"
    return "segment" if cross(vsub(t[1],t[0]),vsub(t[2],t[0]))==(0,0,0) else "nondegenerate"
def pos(p,t):
    k=tri_kind(t)
    if k=="point": return "point_itself" if p==t[0] else None
    if k=="segment":
        ends=sorted(set(t)); a,b=ends[0],ends[-1]
        # extremes by squared distance
        a,b=max(((dot(vsub(x,y),vsub(x,y)),x,y) for x in set(t) for y in set(t)))[1:]
        d=vsub(b,a); s=dot(vsub(p,a),d)/dot(d,d)
        if vadd(a,vmul(d,s))!=p or s<0 or s>1: return None
        return "segment_endpoint" if s in (Fr(0),Fr(1)) else "segment_interior"
    n=cross(vsub(t[1],t[0]),vsub(t[2],t[0]))
    if dot(n,vsub(p,t[0]))!=0: return None
    e1,e2,w=vsub(t[1],t[0]),vsub(t[2],t[0]),vsub(p,t[0])
    g11,g12,g22=dot(e1,e1),dot(e1,e2),dot(e2,e2); det=g11*g22-g12*g12
    u=(g22*dot(w,e1)-g12*dot(w,e2))/det; v=(g11*dot(w,e2)-g12*dot(w,e1))/det
    bc=(1-u-v,u,v)
    if any(c<0 for c in bc): return None
    z=sum(c==0 for c in bc)
    return "interior" if z==0 else ("edge" if z==1 else "vertex")
def inside(p,t): return pos(p,t) is not None
def seg_plane(a,b,t):
    if tri_kind(t)!="nondegenerate": return []
    n=cross(vsub(t[1],t[0]),vsub(t[2],t[0])); d=vsub(b,a); den=dot(n,d)
    if den==0: return []
    s=dot(n,vsub(t[0],a))/den
    return [vadd(a,vmul(d,s))] if 0<=s<=1 else []
def seg_seg(a,b,c,d):
    u,v=vsub(b,a),vsub(d,c); out=[]
    for i,j in ((0,1),(0,2),(1,2)):
        det=u[i]*(-v[j])-u[j]*(-v[i])
        if det==0: continue
        rhs=vsub(c,a)
        s=(rhs[i]*(-v[j])-rhs[j]*(-v[i]))/det; tt=(u[i]*rhs[j]-u[j]*rhs[i])/det
        if 0<=s<=1 and 0<=tt<=1 and vadd(a,vmul(u,s))==vadd(c,vmul(v,tt)):
            out.append(vadd(a,vmul(u,s)))
        break
    return out
def common(A,B):
    cand=[p for p in A+B if inside(p,A) and inside(p,B)]
    for t,u in ((A,B),(B,A)):
        for i in range(3): cand+=seg_plane(t[i],t[(i+1)%3],u)
    for i in range(3):
        for j in range(3): cand+=seg_seg(A[i],A[(i+1)%3],B[j],B[(j+1)%3])
    pts=sorted({p for p in cand if inside(p,A) and inside(p,B)})
    if not pts: return -1,None,None
    if len(pts)==1: return 0,pts[0],pts[0]
    # dimension via rank of differences
    rows=[list(vsub(p,pts[0])) for p in pts[1:]]; r=0
    for col in range(3):
        piv=next((i for i in range(r,len(rows)) if rows[i][col]!=0),None)
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]; pv=rows[r][col]
        rows[r]=[x/pv for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][col]!=0:
                f=rows[i][col]; rows[i]=[x-f*y for x,y in zip(rows[i],rows[r])]
        r+=1
    if r!=1: return r,None,None
    d=next(vsub(p,pts[0]) for p in pts if p!=pts[0])
    proj=sorted(pts,key=lambda p:dot(p,d))
    e1,e2=sorted([proj[0],proj[-1]])  # lexicographic x,y,z
    return 1,e1,e2
T=[P(0,0,0),P(4,0,0),P(0,4,0)]
SEG=lambda a,b:[a,b,a]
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
existing={r["endpoint_ordered_pair"]:r for r in csv.DictReader(open("priority428-endpoint-combinations.csv"))}
assert len(existing)==25
rows=[]
for idx,(combo,A,B) in enumerate(EXAMPLES,1):
    dim,e1,e2=common(A,B); assert dim==1,(combo,dim)
    a1=f"{pos(e1,A)}/{pos(e1,B)}"; a2=f"{pos(e2,A)}/{pos(e2,B)}"
    dim_s,f1,f2=common(B,A); assert dim_s==1 and (f1,f2)==(e1,e2)
    s1=f"{pos(f1,B)}/{pos(f1,A)}"; s2=f"{pos(f2,B)}/{pos(f2,A)}"
    swap_ok=(s1=="/".join(reversed(a1.split("/"))) and s2=="/".join(reversed(a2.split("/"))))
    ev=existing[combo]["evidence"]; match=(f"{a1};{a2}"==ev)
    assert combo in (a1,a2) and match and swap_ok,(combo,a1,a2,ev)
    rows.append([f"D1-{idx:02d}",combo,";".join(fmt(p) for p in A),";".join(fmt(p) for p in B),dim,fmt(e1),fmt(e2),a1,a2,"exact" if swap_ok else "mismatch","exact" if match else "mismatch","verified"])
with open("priority443-dimension1-recheck.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["case_id","endpoint_ordered_pair","triangle_a","triangle_b","dimension","endpoint1","endpoint2","endpoint1_attributes","endpoint2_attributes","ab_swap","existing_evidence_match","status"]); w.writerows(rows)
IMP=[
 ("interior/interior","Both sides interior at a common-segment endpoint: each triangle contains a relative neighbourhood of the endpoint within its plane, and the common line direction lies in both planes, so the common part extends past the endpoint, contradicting endpoint maximality."),
 ("interior/segment_interior","Interior on one side and segment_interior on the other: the segment contains points past the endpoint along the common line, and the interior side contains the line direction locally, so the common part extends past the endpoint, contradiction."),
 ("segment_interior/interior","Mirror of interior/segment_interior with A/B exchanged: extension past the endpoint on both sides, contradiction."),
 ("segment_interior/segment_interior","Both degenerate segments contain the endpoint in their relative interior, so each contains points past it along the common line; the common part extends, contradiction."),
]
irows=[]
for idx,(combo,reason) in enumerate(IMP,1):
    assert existing[combo]["status"]=="impossible_by_geometry"
    irows.append([f"D1-X{idx}",combo,reason,"extension_contradiction","verified_individual"])
with open("priority443-dimension1-impossible-review.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["case_id","endpoint_ordered_pair","geometric_reason","method","status"]); w.writerows(irows)
combos=[r[1] for r in rows]+[r[1] for r in irows]
assert len(combos)==25 and len(set(combos))==25 and set(combos)==set(existing)
with open("priority443-dimension1-summary.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["check","result"])
    w.writerow(["combinations_total",25]); w.writerow(["realizable_recomputed_exact",21])
    w.writerow(["impossible_individually_reviewed",4]); w.writerow(["ab_swap_exact",21])
    w.writerow(["existing_evidence_exact",21]); w.writerow(["status","verified"])
print("dimension1 recheck 21 exact, impossible 4 reviewed, total 25")
