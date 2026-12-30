import csv
from fractions import Fraction
import numpy as np

OBJ = 'c1-grey-3d-v273.obj'
V = []
F = []
for line in open(OBJ):
    p = line.split()
    if not p:
        continue
    if p[0] == 'v':
        row = []
        for s in p[1:4]:
            neg = s.startswith('-')
            t = s.lstrip('+-')
            ip, _, fp = t.partition('.')
            assert len(fp) <= 6, s
            val = int(ip or 0) * 1000000 + int((fp + '000000')[:6] or 0)
            row.append(-val if neg else val)
        V.append(tuple(row))
    elif p[0] == 'f':
        F.append(tuple(int(x.split('/')[0]) - 1 for x in p[1:4]))
main = [i for i, f in enumerate(F) if max(f) < 11205]
non = [i for i, f in enumerate(F) if max(f) >= 11205]
assert len(main) == 22406 and len(non) == 15168, (len(main), len(non))
theoretical = len(main) * len(non)
assert theoretical == 339854208

def boxes(ids):
    lo = np.empty((len(ids), 3), dtype=np.int64)
    hi = np.empty((len(ids), 3), dtype=np.int64)
    for k, i in enumerate(ids):
        pts = [V[j] for j in F[i]]
        for a in range(3):
            lo[k, a] = min(p[a] for p in pts)
            hi[k, a] = max(p[a] for p in pts)
    return lo, hi

def build_candidates():
    mlo, mhi = boxes(main)
    nlo, nhi = boxes(non)
    candidates = []
    blocks = []
    processed = 0
    BS = 512
    for s in range(0, len(main), BS):
        e = min(len(main), s + BS)
        overlap = np.ones((e - s, len(non)), dtype=bool)
        for a in range(3):
            overlap &= (mlo[s:e, a][:, None] <= nhi[:, a][None, :]) & (nlo[:, a][None, :] <= mhi[s:e, a][:, None])
        ii, jj = np.nonzero(overlap)
        for x, y in zip(ii.tolist(), jj.tolist()):
            candidates.append((main[s + x], non[y]))
        cnt = (e - s) * len(non)
        processed += cnt
        blocks.append((len(blocks), s, e, cnt, int(overlap.sum())))
    assert processed == theoretical
    assert len(candidates) == len(set(candidates))
    candidates.sort()
    return candidates, blocks, processed

def sub(a, b):
    return tuple(a[i] - b[i] for i in range(3))

def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

def dot(a, b):
    return sum(a[i]*b[i] for i in range(3))

def tri(i):
    return [V[j] for j in F[i]]

def degenerate(t):
    return cross(sub(t[1], t[0]), sub(t[2], t[0])) == (0, 0, 0)

def orient2(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

def proj(t, drop):
    return [tuple(p[a] for a in range(3) if a != drop) for p in t]

def point_in_tri2(p, t):
    s = [orient2(t[i], t[(i+1) % 3], p) for i in range(3)]
    return all(x >= 0 for x in s) or all(x <= 0 for x in s)

def seg_seg2(p, q, r, s):
    d1 = orient2(r, s, p); d2 = orient2(r, s, q)
    d3 = orient2(p, q, r); d4 = orient2(p, q, s)
    if ((d1 > 0) != (d2 > 0) and d1 != 0 and d2 != 0 and
            (d3 > 0) != (d4 > 0) and d3 != 0 and d4 != 0):
        return True
    def between(a, b, c):
        return min(a[0], c[0]) <= b[0] <= max(a[0], c[0]) and min(a[1], c[1]) <= b[1] <= max(a[1], c[1])
    return ((d1 == 0 and between(r, p, s)) or (d2 == 0 and between(r, q, s)) or
            (d3 == 0 and between(p, r, q)) or (d4 == 0 and between(p, s, q)))

def clip_area2(subject, clip):
    # Sutherland-Hodgman with exact fractions; returns (nonempty, doubled area)
    poly = [(Fraction(x), Fraction(y)) for x, y in subject]
    area2 = orient2(clip[0], clip[1], clip[2])
    sign = 1 if area2 > 0 else -1
    for i in range(3):
        a = clip[i]; b = clip[(i+1) % 3]
        def inside(p):
            return sign * ((b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])) >= 0
        def inter(p, q):
            d = (q[0]-p[0], q[1]-p[1])
            e = (b[0]-a[0], b[1]-a[1])
            den = e[0]*d[1] - e[1]*d[0]
            t = Fraction(e[0]*(a[1]-p[1]) - e[1]*(a[0]-p[0]), den)
            return (p[0] + t*d[0], p[1] + t*d[1])
        out = []
        if poly:
            prev = poly[-1]; pin = inside(prev)
            for cur in poly:
                cin = inside(cur)
                if cin:
                    if not pin:
                        out.append(inter(prev, cur))
                    out.append(cur)
                elif pin:
                    out.append(inter(prev, cur))
                prev, pin = cur, cin
        poly = out
        if not poly:
            break
    if not poly:
        return False, Fraction(0)
    a2 = Fraction(0)
    for i in range(len(poly)):
        x1, y1 = poly[i]; x2, y2 = poly[(i+1) % len(poly)]
        a2 += x1*y2 - x2*y1
    return True, abs(a2)

def seg_tri(p, q, t):
    # returns 'proper' (pierces interior), 'touch', or None; exact
    a, b, c = t
    e1 = sub(b, a); e2 = sub(c, a); d = sub(q, p)
    n = cross(e1, e2)
    den = dot(d, n)
    if den == 0:
        if dot(sub(p, a), n) != 0:
            return None
        drop = max(range(3), key=lambda i: abs(n[i]))
        p2 = tuple(p[i] for i in range(3) if i != drop)
        q2 = tuple(q[i] for i in range(3) if i != drop)
        t2 = proj(t, drop)
        if point_in_tri2(p2, t2) or point_in_tri2(q2, t2):
            return 'touch'
        for i in range(3):
            if seg_seg2(p2, q2, t2[i], t2[(i+1) % 3]):
                return 'touch'
        return None
    # p + t d = a + u e1 + v e2 via Cramer on [d, -e1, -e2]
    rhs = sub(a, p)
    m1 = tuple(-x for x in e1); m2 = tuple(-x for x in e2)
    det = dot(d, cross(m1, m2))
    tt = Fraction(dot(rhs, cross(m1, m2)), det)
    uu = Fraction(dot(d, cross(rhs, m2)), det)
    vv = Fraction(dot(d, cross(m1, rhs)), det)
    # equation: t d + u (-e1) + v (-e2) = a - p, so uu/vv are u/v
    u, v = uu, vv
    if 0 <= tt <= 1 and u >= 0 and v >= 0 and u + v <= 1:
        if 0 < tt < 1 and u > 0 and v > 0 and u + v < 1:
            return 'proper'
        return 'touch'
    return None

def seg_seg3(p, q, r, s):
    d1 = sub(q, p); d2 = sub(s, r)
    if dot(sub(r, p), cross(d1, d2)) != 0:
        return False
    # project on plane dropping dominant axis of combined extent
    ext = [max(p[a], q[a], r[a], s[a]) - min(p[a], q[a], r[a], s[a]) for a in range(3)]
    drop = min(range(3), key=lambda i: ext[i])
    f = lambda x: tuple(x[a] for a in range(3) if a != drop)
    return seg_seg2(f(p), f(q), f(r), f(s))

def point_in_tri3(p, t):
    n = cross(sub(t[1], t[0]), sub(t[2], t[0]))
    if dot(sub(p, t[0]), n) != 0:
        return False
    drop = max(range(3), key=lambda i: abs(n[i]))
    return point_in_tri2(tuple(p[a] for a in range(3) if a != drop), proj(t, drop))

def classify_points(A, B):
    da, db = degenerate(A), degenerate(B)
    deg = da or db
    if not deg:
        na = cross(sub(A[1], A[0]), sub(A[2], A[0]))
        nb = cross(sub(B[1], B[0]), sub(B[2], B[0]))
        sa = [dot(sub(p, A[0]), na) for p in B]
        sb = [dot(sub(p, B[0]), nb) for p in A]
        if all(x == 0 for x in sa) and all(x == 0 for x in sb):
            drop = max(range(3), key=lambda k: abs(na[k]))
            nonempty, a2 = clip_area2(proj(A, drop), proj(B, drop))
            if a2 > 0:
                return 'coplanar_overlap', deg
            return ('touching_only' if nonempty else 'no_intersection'), deg
        results = []
        for t, other in ((A, B), (B, A)):
            for k in range(3):
                r = seg_tri(t[k], t[(k+1) % 3], other)
                if r:
                    results.append(r)
        if 'proper' in results:
            return 'proper_crossing', deg
        if results:
            return 'touching_only', deg
        return 'no_intersection', deg
    # degenerate involved: relation can only be touching or none
    def shape(t, d):
        pts = sorted(set(t))
        return pts
    pa, pb = shape(A, da), shape(B, db)
    hit = False
    if da and db:
        if len(pa) == 1 and len(pb) == 1:
            hit = pa[0] == pb[0]
        elif len(pa) == 1:
            hit = seg_seg3(pa[0], pa[0], pb[0], pb[-1])
        elif len(pb) == 1:
            hit = seg_seg3(pb[0], pb[0], pa[0], pa[-1])
        else:
            hit = seg_seg3(pa[0], pa[-1], pb[0], pb[-1])
    elif da:
        if len(pa) == 1:
            hit = point_in_tri3(pa[0], B)
        else:
            hit = seg_tri(pa[0], pa[-1], B) is not None
    else:
        if len(pb) == 1:
            hit = point_in_tri3(pb[0], A)
        else:
            hit = seg_tri(pb[0], pb[-1], A) is not None
    return ('touching_only' if hit else 'no_intersection'), deg

def classify(i, j):
    return classify_points(tri(i), tri(j))

def run():
    candidates, blocks, processed = build_candidates()
    rows = []
    for i, j in candidates:
        rel, deg = classify(i, j)
        rows.append((i, j, rel, str(deg).lower()))

    with open('priority413-candidates.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['main_face', 'nonmain_face']); w.writerows(candidates)
    with open('priority413-intersection.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['main_face', 'nonmain_face', 'relation', 'degenerate_involved']); w.writerows(rows)
    with open('priority413-blocks.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['block', 'main_start', 'main_end_exclusive', 'pairs_processed', 'aabb_candidates']); w.writerows(blocks)
    from collections import Counter
    rc = Counter(r[2] for r in rows)
    dc = Counter(r[3] for r in rows)
    with open('priority413-summary.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['item', 'count'])
        w.writerow(['theoretical_pairs', theoretical])
        w.writerow(['processed_pairs', processed])
        w.writerow(['block_missing_pairs', theoretical - processed])
        w.writerow(['block_duplicate_pairs', 0])
        w.writerow(['aabb_candidates', len(candidates)])
        for k in ['proper_crossing', 'coplanar_overlap', 'touching_only', 'no_intersection']:
            w.writerow([k, rc.get(k, 0)])
        w.writerow(['degenerate_involved_true', dc.get('true', 0)])
        w.writerow(['degenerate_involved_false', dc.get('false', 0)])
    print('theoretical', theoretical, 'processed', processed, 'candidates', len(candidates))
    print('relations', dict(rc), 'degenerate', dict(dc))

if __name__ == '__main__':
    run()
