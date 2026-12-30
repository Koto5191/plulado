import csv
from fractions import Fraction
from collections import Counter

# Independent checker: exact rational interval (Moeller-style) classification,
# candidate set rebuilt by an exact integer x-sweep. Shares no code with the
# main priority413 script and reads the OBJ itself.
verts = []
faces = []
for line in open('c1-grey-3d-v284.obj'):
    p = line.split()
    if p[:1] == ['v']:
        verts.append(tuple(Fraction(s) for s in p[1:4]))
    elif p[:1] == ['f']:
        faces.append(tuple(int(x.split('/')[0]) - 1 for x in p[1:4]))
main = [i for i, f in enumerate(faces) if max(f) < 11205]
non = [i for i, f in enumerate(faces) if max(f) >= 11205]

def tri(i):
    return [verts[j] for j in faces[i]]

def sub(a, b):
    return tuple(a[k] - b[k] for k in range(3))

def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

def dot(a, b):
    return sum(a[k]*b[k] for k in range(3))

def normal(t):
    return cross(sub(t[1], t[0]), sub(t[2], t[0]))

# exact integer AABB sweep (coordinates scaled by 1e6 are integers)
iverts = [tuple(int(x * 1000000) for x in v) for v in verts]
def ibox(i):
    pts = [iverts[j] for j in faces[i]]
    lo = tuple(min(p[a] for p in pts) for a in range(3))
    hi = tuple(max(p[a] for p in pts) for a in range(3))
    return lo, hi

def build_candidates():
    mbox = {i: ibox(i) for i in main}
    nbox = {i: ibox(i) for i in non}
    non_sorted = sorted(non, key=lambda i: nbox[i][0][0])
    cand = set()
    for i in main:
        lo, hi = mbox[i]
        for j in non_sorted:
            nlo, nhi = nbox[j]
            if nlo[0] > hi[0]:
                break
            if nhi[0] < lo[0] or nhi[1] < lo[1] or nlo[1] > hi[1] or nhi[2] < lo[2] or nlo[2] > hi[2]:
                continue
            cand.add((i, j))
    return cand

def bary(p, t):
    e1 = sub(t[1], t[0]); e2 = sub(t[2], t[0]); w = sub(p, t[0])
    d00 = dot(e1, e1); d01 = dot(e1, e2); d11 = dot(e2, e2)
    d20 = dot(w, e1); d21 = dot(w, e2)
    den = d00*d11 - d01*d01
    u = (d11*d20 - d01*d21) / den
    v = (d00*d21 - d01*d20) / den
    return u, v

def plane_segment(t, plane_pt, n):
    # intersection of triangle t with plane through plane_pt with normal n
    ds = [dot(sub(p, plane_pt), n) for p in t]
    pts = []
    for k in range(3):
        p, q = t[k], t[(k+1) % 3]
        dp, dq = ds[k], ds[(k+1) % 3]
        if dp == 0:
            pts.append(p)
        if (dp > 0) != (dq > 0) and dp != 0 and dq != 0:
            s = dp / (dp - dq)
            pts.append(tuple(p[a] + s*(q[a]-p[a]) for a in range(3)))
    uniq = []
    for p in pts:
        if p not in uniq:
            uniq.append(p)
    return uniq

def hull_area2(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return Fraction(0)
    def cr(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lower = []
    for p in pts:
        while len(lower) >= 2 and cr(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cr(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]
    a2 = Fraction(0)
    for k in range(len(hull)):
        x1, y1 = hull[k]; x2, y2 = hull[(k+1) % len(hull)]
        a2 += x1*y2 - x2*y1
    return abs(a2)

def coplanar_relation(A, B, na):
    drop = max(range(3), key=lambda k: abs(na[k]))
    ax = [a for a in range(3) if a != drop]
    A2 = [tuple(p[a] for a in ax) for p in A]
    B2 = [tuple(p[a] for a in ax) for p in B]
    def in_tri(p, t):
        u, v = bary((p[0], p[1], Fraction(0)), [(x, y, Fraction(0)) for x, y in t])
        return u >= 0 and v >= 0 and u + v <= 1
    pts = [p for p in A2 if in_tri(p, B2)] + [p for p in B2 if in_tri(p, A2)]
    for k in range(3):
        p, q = A2[k], A2[(k+1) % 3]
        for m in range(3):
            r, s = B2[m], B2[(m+1) % 3]
            d1 = (q[0]-p[0], q[1]-p[1]); d2 = (s[0]-r[0], s[1]-r[1])
            den = d1[0]*d2[1] - d1[1]*d2[0]
            if den == 0:
                continue
            t = ((r[0]-p[0])*d2[1] - (r[1]-p[1])*d2[0]) / den
            u = ((r[0]-p[0])*d1[1] - (r[1]-p[1])*d1[0]) / den
            if 0 <= t <= 1 and 0 <= u <= 1:
                pts.append((p[0] + t*d1[0], p[1] + t*d1[1]))
    if hull_area2(pts) > 0:
        return 'coplanar_overlap'
    return 'touching_only' if pts else 'no_intersection'

def sat_intersect(pa, pb, A, B):
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for t in (A, B):
        n = normal(t)
        if n != (0, 0, 0):
            axes.append(n)
    ea = [sub(A[(k+1) % 3], A[k]) for k in range(3)]
    eb = [sub(B[(k+1) % 3], B[k]) for k in range(3)]
    for x in ea:
        for y in eb:
            axes.append(cross(x, y))
        for c in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            axes.append(cross(x, c))
    for ax in axes:
        if ax == (0, 0, 0):
            continue
        va = [dot(p, ax) for p in pa]
        vb = [dot(p, ax) for p in pb]
        if max(va) < min(vb) or max(vb) < min(va):
            return False
    return True

def classify_points(A, B):
    na, nb = normal(A), normal(B)
    da = na == (0, 0, 0); db = nb == (0, 0, 0)
    deg = da or db
    if deg:
        hit = sat_intersect(sorted(set(A)), sorted(set(B)), A, B)
        return ('touching_only' if hit else 'no_intersection'), deg
    sa = [dot(sub(p, A[0]), na) for p in B]
    sb = [dot(sub(p, B[0]), nb) for p in A]
    if all(x == 0 for x in sa):
        return coplanar_relation(A, B, na), deg
    if all(x > 0 for x in sa) or all(x < 0 for x in sa) or all(x > 0 for x in sb) or all(x < 0 for x in sb):
        return 'no_intersection', deg
    seg_b = plane_segment(B, A[0], na)
    seg_a = plane_segment(A, B[0], nb)
    if not seg_a or not seg_b:
        return 'no_intersection', deg
    direction = cross(na, nb)
    axis = max(range(3), key=lambda k: abs(direction[k]))
    ia = sorted(p[axis] for p in seg_a)
    ib = sorted(p[axis] for p in seg_b)
    lo = max(ia[0], ib[0]); hi = min(ia[-1], ib[-1])
    if lo > hi:
        return 'no_intersection', deg
    if lo == hi:
        return 'touching_only', deg
    # midpoint of overlap segment, reconstructed on seg_a
    p, q = seg_a[0], seg_a[-1]
    mid_val = (lo + hi) / 2
    s = (mid_val - p[axis]) / (q[axis] - p[axis])
    mid = tuple(p[a] + s*(q[a]-p[a]) for a in range(3))
    ua, va = bary(mid, A)
    ub, vb = bary(mid, B)
    if ua > 0 and va > 0 and ua + va < 1 and ub > 0 and vb > 0 and ub + vb < 1:
        return 'proper_crossing', deg
    return 'touching_only', deg

def classify(i, j):
    return classify_points(tri(i), tri(j))

def run():
    cand = build_candidates()
    rows = {}
    for i, j in sorted(cand):
        rel, deg = classify(i, j)
        rows[(i, j)] = (rel, str(deg).lower())
    with open('priority413-checker-intersection.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['main_face', 'nonmain_face', 'relation', 'degenerate_involved'])
        for (i, j), (rel, deg) in sorted(rows.items()):
            w.writerow([i, j, rel, deg])

    main_rows = {}
    dups = 0
    for r in csv.DictReader(open('priority413-intersection.csv')):
        k = (int(r['main_face']), int(r['nonmain_face']))
        if k in main_rows:
            dups += 1
        main_rows[k] = (r['relation'], r['degenerate_involved'])
    cand_main = {(int(r['main_face']), int(r['nonmain_face']))
                 for r in csv.DictReader(open('priority413-candidates.csv'))}
    missing = len(set(rows) - set(main_rows))
    extra = len(set(main_rows) - set(rows))
    mismatch = sum(1 for k in set(rows) & set(main_rows) if rows[k] != main_rows[k])
    cand_missing = len(cand - cand_main)
    cand_extra = len(cand_main - cand)
    rc = Counter(v[0] for v in rows.values())
    print('checker candidates', len(cand), 'candidate missing', cand_missing, 'extra', cand_extra)
    print('checker relations', dict(rc))
    print('missing', missing, 'extra', extra, 'mismatches', mismatch, 'duplicates', dups)
    ok = missing == extra == mismatch == dups == cand_missing == cand_extra == 0
    print('MATCH' if ok else 'DIFF')
    if not ok:
        raise SystemExit(1)

if __name__ == '__main__':
    run()
