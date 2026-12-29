import csv
from fractions import Fraction
import priority413_exact_intersection as base
import priority413_exact_intersection_check as checker

PAIRS = [(37398, 37421), (37399, 37420), (37400, 37419), (37401, 37418),
         (37411, 37424), (37412, 37423), (37413, 37422)]
V, F = base.V, base.F

def fr(x):
    x = Fraction(x)
    return f'{x.numerator}/{x.denominator}'

def pt(p):
    return '(' + ','.join(fr(c) for c in p) + ')'

def bary3(p, t):
    u, v = checker.bary(tuple(Fraction(c) for c in p),
                        [tuple(Fraction(c) for c in q) for q in t])
    return (1 - u - v, u, v)

def position(b):
    if any(x < 0 for x in b):
        return 'outside'
    z = sum(1 for x in b if x == 0)
    return {0: 'interior', 1: 'edge', 2: 'vertex'}.get(z, 'degenerate_point')

def sign(x):
    return '+' if x > 0 else ('-' if x < 0 else '0')

def exact_segment(t, plane_pt, n):
    ds = [base.dot(base.sub(p, plane_pt), n) for p in t]
    pts = []
    for k in range(3):
        p, q = t[k], t[(k + 1) % 3]
        dp, dq = ds[k], ds[(k + 1) % 3]
        if dp == 0:
            pts.append(tuple(Fraction(c) for c in p))
        if (dp > 0) != (dq > 0) and dp != 0 and dq != 0:
            f = Fraction(dp, dp - dq)
            pts.append(tuple(Fraction(p[a]) + f * (q[a] - p[a]) for a in range(3)))
    uniq = []
    for p in pts:
        if p not in uniq:
            uniq.append(p)
    return uniq

def run():
    geo = []; main_rows = []; checker_rows = []; comp = []
    for idx, (i, j) in enumerate(PAIRS, 1):
        A, B = base.tri(i), base.tri(j)
        na = base.cross(base.sub(A[1], A[0]), base.sub(A[2], A[0]))
        nb = base.cross(base.sub(B[1], B[0]), base.sub(B[2], B[0]))
        da = base.dot(na, A[0]); db = base.dot(nb, B[0])
        sa = [base.dot(base.sub(p, A[0]), na) for p in B]
        sb = [base.dot(base.sub(p, B[0]), nb) for p in A]
        seg_b = exact_segment(B, A[0], na)
        seg_a = exact_segment(A, B[0], nb)
        chk_seg_b = checker.plane_segment(B, A[0], na)
        chk_seg_a = checker.plane_segment(A, B[0], nb)
        direction = base.cross(na, nb)
        axis = max(range(3), key=lambda k: abs(direction[k]))
        ia = sorted(Fraction(p[axis]) for p in seg_a)
        ib = sorted(Fraction(p[axis]) for p in seg_b)
        lo = max(ia[0], ib[0]); hi = min(ia[-1], ib[-1])
        # overlap endpoints reconstructed on seg_a
        p0, q0 = seg_a[0], seg_a[-1]
        def at(val):
            s = (val - Fraction(p0[axis])) / (Fraction(q0[axis]) - Fraction(p0[axis]))
            return tuple(Fraction(p0[a]) + s * (Fraction(q0[a]) - Fraction(p0[a])) for a in range(3))
        ends = [at(lo), at(hi)]
        mid = tuple((ends[0][a] + ends[1][a]) / 2 for a in range(3))
        row = {'pair_no': idx, 'face1': i, 'face2': j,
               'face1_vertices': ';'.join(map(str, F[i])),
               'face2_vertices': ';'.join(map(str, F[j])),
               'face1_coords': ';'.join(pt(p) for p in A),
               'face2_coords': ';'.join(pt(p) for p in B),
               'plane1_normal': pt(na), 'plane1_constant': da,
               'plane2_normal': pt(nb), 'plane2_constant': db,
               'face2_vertex_signs_vs_plane1': ''.join(sign(x) for x in sa),
               'face1_vertex_signs_vs_plane2': ''.join(sign(x) for x in sb),
               'intersection_line_direction': pt(direction),
               'dominant_axis': axis,
               'overlap_interval_lo': fr(lo), 'overlap_interval_hi': fr(hi),
               'overlap_endpoint1': pt(ends[0]), 'overlap_endpoint2': pt(ends[1]),
               'overlap_midpoint': pt(mid)}
        for label, p in [('endpoint1', ends[0]), ('endpoint2', ends[1]), ('midpoint', mid)]:
            for tlabel, t in [('face1', A), ('face2', B)]:
                b = bary3(p, t)
                row[f'{label}_bary_{tlabel}'] = ';'.join(fr(x) for x in b)
                row[f'{label}_bary_signs_{tlabel}'] = ''.join(sign(x) for x in b)
                row[f'{label}_position_{tlabel}'] = position(b)
        geo.append(row)
        # main classifier intermediates
        results = []
        for t, other, name in [(A, B, 'face1_edges_vs_face2'), (B, A, 'face2_edges_vs_face1')]:
            for k in range(3):
                r = base.seg_tri(t[k], t[(k + 1) % 3], other)
                results.append(r)
                main_rows.append({'pair_no': idx, 'face1': i, 'face2': j, 'test': name,
                                  'edge': k, 'result': r if r else 'none'})
        main_rel, main_deg = base.classify(i, j)
        # checker intermediates
        chk_rel, chk_deg = checker.classify(i, j)
        checker_rows.append({'pair_no': idx, 'face1': i, 'face2': j,
                             'segment_face1_in_plane2': ';'.join(pt(p) for p in chk_seg_a),
                             'segment_face2_in_plane1': ';'.join(pt(p) for p in chk_seg_b),
                             'dominant_axis': axis,
                             'interval_face1': fr(ia[0]) + '..' + fr(ia[-1]),
                             'interval_face2': fr(ib[0]) + '..' + fr(ib[-1]),
                             'overlap_lo': fr(lo), 'overlap_hi': fr(hi),
                             'midpoint_bary_face1': row['midpoint_bary_face1'],
                             'midpoint_bary_face2': row['midpoint_bary_face2'],
                             'checker_relation': chk_rel,
                             'degenerate_involved': str(chk_deg).lower()})
        comp.append({'pair_no': idx, 'face1': i, 'face2': j,
                     'main_relation': main_rel, 'checker_relation': chk_rel,
                     'degenerate_involved': str(main_deg).lower(),
                     'endpoint1_position_face1': row['endpoint1_position_face1'],
                     'endpoint1_position_face2': row['endpoint1_position_face2'],
                     'endpoint2_position_face1': row['endpoint2_position_face1'],
                     'endpoint2_position_face2': row['endpoint2_position_face2'],
                     'midpoint_position_face1': row['midpoint_position_face1'],
                     'midpoint_position_face2': row['midpoint_position_face2'],
                     'main_edge_results': ';'.join(r if r else 'none' for r in results)})
        print(idx, i, j, 'main', main_rel, 'checker', chk_rel,
              'mid', row['midpoint_position_face1'], row['midpoint_position_face2'],
              'ends', row['endpoint1_position_face1'], row['endpoint1_position_face2'],
              row['endpoint2_position_face1'], row['endpoint2_position_face2'])
    for fn, rows in [('priority418-seven-pairs-geometry.csv', geo),
                     ('priority418-seven-pairs-main-intermediate.csv', main_rows),
                     ('priority418-seven-pairs-checker-intermediate.csv', checker_rows),
                     ('priority418-seven-pairs-comparison.csv', comp)]:
        with open(fn, 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)

if __name__ == '__main__':
    run()
