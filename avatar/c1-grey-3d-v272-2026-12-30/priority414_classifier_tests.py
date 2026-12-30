import csv
import priority413_exact_intersection as main_clf
import priority413_exact_intersection_check as checker_clf

# Synthetic cases with geometrically determined expected relations.
# Expected values are fixed from the coordinates, not from classifier output.
A = [(0, 0, 0), (4, 0, 0), (0, 4, 0)]
CASES = [
    ('proper_crossing_interior', A, [(1, 1, -1), (2, 1, 1), (1, 2, 1)], 'proper_crossing', False),
    ('coplanar_overlap_area', A, [(1, 1, 0), (5, 1, 0), (1, 5, 0)], 'coplanar_overlap', False),
    ('coplanar_point_touch', A, [(4, 0, 0), (6, 0, 0), (4, 2, 0)], 'touching_only', False),
    ('coplanar_segment_touch', A, [(4, 0, 0), (0, 4, 0), (4, 4, 0)], 'touching_only', False),
    ('noncoplanar_vertex_interior_touch', A, [(1, 1, 0), (2, 2, 2), (0, 2, 2)], 'touching_only', False),
    ('no_intersection_separated', A, [(10, 10, 10), (14, 10, 10), (10, 14, 10)], 'no_intersection', False),
    ('no_intersection_aabb_overlap', A, [(3, 3, -1), (5, 3, 1), (3, 5, 1)], 'no_intersection', False),
    ('coplanar_no_intersection_aabb_overlap', A, [(3, 3, 0), (5, 3, 0), (3, 5, 0)], 'no_intersection', False),
    ('degenerate_point_inside', [(1, 1, 0)] * 3, A, 'touching_only', True),
    ('degenerate_point_away', [(10, 10, 0)] * 3, A, 'no_intersection', True),
    ('degenerate_segment_pierces', [(1, 1, -1), (1, 1, 1), (1, 1, 0)], A, 'touching_only', True),
    ('degenerate_segment_endpoint_touch', [(4, 0, 0), (6, 0, 0), (5, 0, 0)], A, 'touching_only', True),
    ('degenerate_segment_away', [(10, 10, -1), (10, 10, 1), (10, 10, 0)], A, 'no_intersection', True),
    ('degenerate_collinear_overlap', [(0, 0, 0), (2, 0, 0), (1, 0, 0)],
     [(1, 0, 0), (3, 0, 0), (2, 0, 0)], 'touching_only', True),
    ('degenerate_collinear_away', [(0, 0, 0), (2, 0, 0), (1, 0, 0)],
     [(5, 0, 0), (7, 0, 0), (6, 0, 0)], 'no_intersection', True),
    ('degenerate_collinear_point_touch', [(0, 0, 0), (2, 0, 0), (1, 0, 0)],
     [(2, 0, 0), (4, 0, 0), (3, 0, 0)], 'touching_only', True),
    ('degenerate_point_on_segment', [(1, 0, 0)] * 3,
     [(0, 0, 0), (2, 0, 0), (1, 0, 0)], 'touching_only', True),
    ('degenerate_point_off_segment', [(1, 1, 0)] * 3,
     [(0, 0, 0), (2, 0, 0), (1, 0, 0)], 'no_intersection', True),
]


def main():
    rows = []
    seen = set()
    for case_id, ta, tb, exp_rel, exp_deg in CASES:
        assert case_id not in seen
        seen.add(case_id)
        m_rel, m_deg = main_clf.classify_points(ta, tb)
        c_rel, c_deg = checker_clf.classify_points(ta, tb)
        ok = (m_rel, m_deg) == (exp_rel, exp_deg) == (c_rel, c_deg)
        rows.append([case_id, str(ta), str(tb), exp_rel, str(exp_deg).lower(),
                     m_rel, str(m_deg).lower(), c_rel, str(c_deg).lower(),
                     str(ok).lower()])
    with open('priority414-classifier-tests.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['case_id', 'triangle_a', 'triangle_b', 'expected_relation',
                    'expected_degenerate_involved', 'main_relation',
                    'main_degenerate_involved', 'checker_relation',
                    'checker_degenerate_involved', 'all_match'])
        w.writerows(rows)
    passed = sum(1 for r in rows if r[-1] == 'true')
    print('cases', len(rows), 'all_match', passed, 'mismatches', len(rows) - passed)
    for r in rows:
        if r[-1] != 'true':
            print('MISMATCH', r)
    if passed != len(rows):
        raise SystemExit(1)
    print('MATCH')


if __name__ == '__main__':
    main()
