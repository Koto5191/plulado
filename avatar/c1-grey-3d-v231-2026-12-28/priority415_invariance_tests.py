import csv
from itertools import permutations
import priority413_exact_intersection as main_clf
import priority413_exact_intersection_check as checker_clf
from priority414_classifier_tests import CASES

# Invariance tests: expected values are the geometrically fixed v219 values,
# unchanged under relation-preserving integer transforms.
rows = []
seen = set()

def add(case_id, transform_id, kind, ta, tb, exp_rel, exp_deg):
    key = (case_id, transform_id)
    assert key not in seen, key
    seen.add(key)
    m_rel, m_deg = main_clf.classify_points(ta, tb)
    c_rel, c_deg = checker_clf.classify_points(ta, tb)
    ok = (m_rel, m_deg) == (exp_rel, exp_deg) == (c_rel, c_deg)
    rows.append([case_id, transform_id, kind, str(ta), str(tb), exp_rel,
                 str(exp_deg).lower(), m_rel, str(m_deg).lower(), c_rel,
                 str(c_deg).lower(), str(ok).lower()])

for case_id, ta, tb, exp_rel, exp_deg in CASES:
    for pa in permutations(range(3)):
        for pb in permutations(range(3)):
            add(case_id, 'vertex_order_a%s_b%s' % (''.join(map(str, pa)),
                ''.join(map(str, pb))), 'vertex_order',
                [ta[i] for i in pa], [tb[i] for i in pb], exp_rel, exp_deg)
    add(case_id, 'swap_original', 'input_swap', ta, tb, exp_rel, exp_deg)
    add(case_id, 'swap_exchanged', 'input_swap', tb, ta, exp_rel, exp_deg)
    for vec in [(1, -2, 3), (-17, 31, -47), (1000, -2000, 3000)]:
        add(case_id, 'translate_%d_%d_%d' % vec, 'translation',
            [tuple(p[i] + vec[i] for i in range(3)) for p in ta],
            [tuple(p[i] + vec[i] for i in range(3)) for p in tb],
            exp_rel, exp_deg)
    for axes in permutations(range(3)):
        for signs in [(sx, sy, sz) for sx in (1, -1) for sy in (1, -1)
                      for sz in (1, -1)]:
            def tf(p, axes=axes, signs=signs):
                return tuple(signs[i] * p[axes[i]] for i in range(3))
            add(case_id, 'axis_%s_sign_%s' % (''.join(map(str, axes)),
                ''.join('p' if s > 0 else 'm' for s in signs)), 'axis_transform',
                [tf(p) for p in ta], [tf(p) for p in tb], exp_rel, exp_deg)

with open('priority415-invariance-tests.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['case_id', 'transform_id', 'transform_kind', 'triangle_a',
                'triangle_b', 'expected_relation',
                'expected_degenerate_involved', 'main_relation',
                'main_degenerate_involved', 'checker_relation',
                'checker_degenerate_involved', 'all_match'])
    w.writerows(rows)
from collections import Counter
planned = {'vertex_order': 648, 'input_swap': 36, 'translation': 54,
           'axis_transform': 864}
executed = Counter(r[2] for r in rows)
passed = Counter(r[2] for r in rows if r[-1] == 'true')
for kind in planned:
    print(kind, 'planned', planned[kind], 'executed', executed[kind],
          'passed', passed[kind])
total_passed = sum(passed.values())
print('total', len(rows), 'all_match', total_passed,
      'mismatches', len(rows) - total_passed)
for r in rows:
    if r[-1] != 'true':
        print('MISMATCH', r[:3], r[5:])
if len(rows) != 1602 or total_passed != len(rows) or executed != Counter(planned):
    raise SystemExit(1)
print('MATCH')
