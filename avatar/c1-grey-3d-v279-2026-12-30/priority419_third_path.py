import csv
from fractions import Fraction
import priority413_exact_intersection as main_clf
import priority413_exact_intersection_check as checker_clf

PAIRS = [(37398, 37421), (37399, 37420), (37400, 37419), (37401, 37418),
         (37411, 37424), (37412, 37423), (37413, 37422)]
SYNTHETIC = ([(-1, 1, 0), (5, 0, 0), (0, 4, 2)],
             [(-5, 0, 0), (0, 4, 2), (1, 1, 0)])

def load_obj(path):
    verts, faces = [], []
    for line in open(path):
        t = line.split()
        if not t:
            continue
        if t[0] == 'v':
            verts.append(tuple(Fraction(x) * 1000000 for x in t[1:4]))
        elif t[0] == 'f':
            faces.append(tuple(int(x.split('/')[0]) for x in t[1:4]))
    return verts, faces

def sub(a, b):
    return tuple(a[i] - b[i] for i in range(3))

def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])

def dot(a, b):
    return sum(a[i] * b[i] for i in range(3))

def plane(t):
    n = cross(sub(t[1], t[0]), sub(t[2], t[0]))
    return n, dot(n, t[0])

def tri_plane_segment(t, n, d):
    vals = [dot(n, p) - d for p in t]
    pts = []
    for k in range(3):
        p, q = t[k], t[(k + 1) % 3]
        vp, vq = vals[k], vals[(k + 1) % 3]
        if vp == 0:
            pts.append(p)
        if vp * vq < 0:
            f = Fraction(vp, vp - vq)
            pts.append(tuple(p[i] + f * (q[i] - p[i]) for i in range(3)))
    out = []
    for p in pts:
        if p not in out:
            out.append(p)
    return out

def barycentric(p, t):
    # Solve p = a*t0 + b*t1 + c*t2, a+b+c=1 by Cramer's rule on edge basis.
    e1, e2, w = sub(t[1], t[0]), sub(t[2], t[0]), sub(p, t[0])
    g11, g12, g22 = dot(e1, e1), dot(e1, e2), dot(e2, e2)
    h1, h2 = dot(w, e1), dot(w, e2)
    det = g11 * g22 - g12 * g12
    b = Fraction(h1 * g22 - h2 * g12, det)
    c = Fraction(g11 * h2 - g12 * h1, det)
    return (1 - b - c, b, c)

def position(b):
    if any(x < 0 for x in b):
        return 'outside'
    return {0: 'interior', 1: 'edge', 2: 'vertex'}[sum(1 for x in b if x == 0)]

def fr(x):
    x = Fraction(x)
    return f'{x.numerator}/{x.denominator}'

def pt(p):
    return '(' + ','.join(fr(c) for c in p) + ')'

def common_segment(A, B):
    na, da = plane(A)
    nb, db = plane(B)
    seg_a = tri_plane_segment(A, nb, db)
    seg_b = tri_plane_segment(B, na, da)
    direction = cross(na, nb)
    axis = max(range(3), key=lambda k: abs(direction[k]))
    ia = sorted(p[axis] for p in seg_a)
    ib = sorted(p[axis] for p in seg_b)
    lo, hi = max(ia[0], ib[0]), min(ia[-1], ib[-1])
    p0, q0 = seg_a[0], seg_a[-1]
    def at(v):
        s = Fraction(v - p0[axis], q0[axis] - p0[axis])
        return tuple(p0[i] + s * (q0[i] - p0[i]) for i in range(3))
    ends = [at(lo), at(hi)]
    mid = tuple((ends[0][i] + ends[1][i]) / 2 for i in range(3))
    length2 = dot(sub(ends[1], ends[0]), sub(ends[1], ends[0]))
    dim = 1 if hi > lo else (0 if hi == lo else -1)
    return ends, mid, length2, dim

def record(label, A, B):
    ends, mid, length2, dim = common_segment(A, B)
    row = {'case': label, 'common_dimension': dim,
           'endpoint1': pt(ends[0]), 'endpoint2': pt(ends[1]),
           'midpoint': pt(mid), 'length_squared_scaled': fr(length2),
           'length_positive': str(length2 > 0).lower()}
    for name, p in [('endpoint1', ends[0]), ('endpoint2', ends[1]), ('midpoint', mid)]:
        for tn, t in [('tri1', A), ('tri2', B)]:
            b = barycentric(p, t)
            row[f'{name}_bary_{tn}'] = ';'.join(fr(x) for x in b)
            row[f'{name}_position_{tn}'] = position(b)
    return row

def run():
    verts, faces = load_obj('c1-grey-3d-v279.obj')
    third, paths = [], []
    for idx, (i, j) in enumerate(PAIRS, 1):
        A = [verts[v - 1] for v in faces[i]]
        B = [verts[v - 1] for v in faces[j]]
        row = record(f'pair{idx}', A, B)
        row.update({'face1': i, 'face2': j,
                    'face1_vertices': ';'.join(map(str, faces[i])),
                    'face2_vertices': ';'.join(map(str, faces[j]))})
        third.append(row)
        edge_results = []
        for t, other in [(A, B), (B, A)]:
            ti = [tuple(int(c) for c in p) for p in t]
            oi = [tuple(int(c) for c in p) for p in other]
            for k in range(3):
                r = main_clf.seg_tri(ti[k], ti[(k + 1) % 3], oi)
                edge_results.append(r if r else 'none')
        paths.append({'case': f'pair{idx}', 'face1': i, 'face2': j,
                      'third_common_dimension': row['common_dimension'],
                      'third_length_positive': row['length_positive'],
                      'third_midpoint_position_tri1': row['midpoint_position_tri1'],
                      'third_midpoint_position_tri2': row['midpoint_position_tri2'],
                      'main_relation': main_clf.classify(i, j)[0],
                      'main_edge_results': ';'.join(edge_results),
                      'checker_relation': checker_clf.classify(i, j)[0],
                      'checker_criterion': 'overlap midpoint barycentric interior in both triangles'})
        print(idx, i, j, 'dim', row['common_dimension'], 'len>0', row['length_positive'],
              row['midpoint_position_tri1'], row['midpoint_position_tri2'],
              paths[-1]['main_relation'], paths[-1]['checker_relation'])
    A = [tuple(Fraction(c) for c in p) for p in SYNTHETIC[0]]
    B = [tuple(Fraction(c) for c in p) for p in SYNTHETIC[1]]
    srow = record('synthetic_boundary_endpoints', A, B)
    srow.update({'tri1': ';'.join(pt(p) for p in A), 'tri2': ';'.join(pt(p) for p in B),
                 'expected_common_dimension': 1, 'expected_length_positive': 'true',
                 'expected_midpoint_position': 'interior/interior',
                 'expected_endpoint_positions': 'edge/edge and vertex/vertex',
                 'main_relation': main_clf.classify_points(SYNTHETIC[0], SYNTHETIC[1])[0],
                 'checker_relation': checker_clf.classify_points(SYNTHETIC[0], SYNTHETIC[1])[0]})
    print('synthetic', srow['common_dimension'], srow['length_positive'],
          srow['endpoint1_position_tri1'], srow['endpoint2_position_tri1'],
          srow['midpoint_position_tri1'], srow['main_relation'], srow['checker_relation'])
    for fn, rows in [('priority419-third-path.csv', third),
                     ('priority419-classifier-paths.csv', paths),
                     ('priority419-synthetic-case.csv', [srow])]:
        with open(fn, 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)

if __name__ == '__main__':
    run()
