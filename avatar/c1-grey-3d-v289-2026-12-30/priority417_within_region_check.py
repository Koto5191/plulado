import csv
from collections import Counter
import priority413_exact_intersection as base
import priority413_exact_intersection_check as checker

V, F = base.V, base.F
REGIONS = [('main_main', base.main), ('nonmain_nonmain', base.non)]

def sweep_candidates(ids):
    lo, hi = base.boxes(ids)
    order = sorted(range(len(ids)), key=lambda k: (lo[k, 0], ids[k]))
    cand = set(); active = []
    for k in order:
        active = [a for a in active if hi[a, 0] >= lo[k, 0]]
        for a in active:
            if all(lo[a, t] <= hi[k, t] and lo[k, t] <= hi[a, t] for t in range(3)):
                i, j = sorted((ids[a], ids[k]))
                cand.add((i, j))
        active.append(k)
    return cand

def category(i, j):
    if set(F[i]) & set(F[j]):
        return 'shared_index'
    ci = {V[k] for k in F[i]}; cj = {V[k] for k in F[j]}
    return 'coordinate_only' if ci & cj else 'no_shared'

def run():
    main_rows = {}; dups = 0
    for r in csv.DictReader(open('priority417-within-region-intersection.csv')):
        k = (r['region'], int(r['face1']), int(r['face2']))
        if k in main_rows:
            dups += 1
        main_rows[k] = (r['category'], r['relation'], r['degenerate_involved'])
    out = []; ok = True; mismatch_rows = []
    for region, ids in REGIONS:
        cand = sweep_candidates(ids)
        rows = {}
        for i, j in sorted(cand):
            rel, deg = checker.classify(i, j)
            rows[(region, i, j)] = (category(i, j), rel, str(deg).lower())
            out.append((region, i, j, rows[(region, i, j)][0], rel, str(deg).lower()))
        mine = {k: v for k, v in main_rows.items() if k[0] == region}
        missing = len(set(rows) - set(mine)); extra = len(set(mine) - set(rows))
        mismatch = sum(1 for k in set(rows) & set(mine) if rows[k] != mine[k])
        for k in sorted(set(rows) & set(mine)):
            if rows[k] != mine[k]:
                mismatch_rows.append((k[0], k[1], k[2], mine[k][0], mine[k][1], rows[k][1], mine[k][2]))
        rc = Counter(v[1] for v in rows.values())
        print(region, 'checker candidates', len(cand), 'missing', missing, 'extra', extra,
              'mismatches', mismatch, 'relations', dict(rc))
        ok = ok and missing == extra == 0
    print('duplicates', dups)
    ok = ok and dups == 0
    with open('priority417-within-region-checker.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['region', 'face1', 'face2', 'category', 'relation', 'degenerate_involved'])
        w.writerows(sorted(out))
    # old comparison: candidate set vs all-mesh AABB candidates (within-region subsets),
    # classified hit/no set vs remaining + coordinate-only classifications
    old_cand = {'main_main': set(), 'nonmain_nonmain': set()}
    for r in csv.DictReader(open('all-mesh-aabb-candidates.csv')):
        reg = r['region'].replace('-', '_')
        if reg in old_cand:
            old_cand[reg].add((int(r['face1']), int(r['face2'])))
    old_class = {}
    import io
    blob = open('remaining-candidates-classification.csv.part-00', 'rb').read() + open('remaining-candidates-classification.csv.part-01', 'rb').read()
    for row in csv.reader(io.StringIO(blob.decode())):
        if not row or row[0] == 'face1':
                continue
        reg = row[11].replace('-', '_')
        if reg in old_cand:
            old_class[(reg, int(row[0]), int(row[1]))] = row[16]
    for r in csv.DictReader(open('coordinate-only-classification.csv')):
        old_class[('nonmain_nonmain', int(r['face1']), int(r['face2']))] = r['classification']
    comp = []
    for region, ids in REGIONS:
        new_cand = {(i, j) for (reg, i, j) in main_rows if reg == region}
        oc = old_cand[region]
        comp.append((region + '_candidates_vs_old_aabb', len(oc), len(new_cand - oc),
                     len(oc - new_cand), len(new_cand & oc)))
        new_hit = {(i, j) for (reg, i, j), v in main_rows.items()
                   if reg == region and v[1] != 'no_intersection'}
        new_no = {(i, j) for (reg, i, j), v in main_rows.items()
                  if reg == region and v[1] == 'no_intersection'}
        old_hit = {(i, j) for (reg, i, j), c in old_class.items()
                   if reg == region and c != 'no_intersection'}
        old_no = {(i, j) for (reg, i, j), c in old_class.items()
                  if reg == region and c == 'no_intersection'}
        comp.append((region + '_hit_vs_old_classified_hit', len(old_hit),
                     len(new_hit - old_hit), len(old_hit - new_hit), len(new_hit & old_hit)))
        comp.append((region + '_no_vs_old_classified_no', len(old_no),
                     len(new_no - old_no), len(old_no - new_no), len(new_no & old_no)))
        print(comp[-3]); print(comp[-2]); print(comp[-1])
    with open('priority417-old-comparison.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['comparison', 'old_rows', 'new_only', 'old_only', 'common'])
        w.writerows(comp)
    with open('priority417-checker-mismatches.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['region', 'face1', 'face2', 'category', 'main_relation', 'checker_relation', 'degenerate_involved'])
        w.writerows(mismatch_rows)
    print('checker mismatches recorded', len(mismatch_rows))
    print('CANDIDATE_SET_MATCH' if ok else 'CANDIDATE_SET_DIFF')
    if not ok:
        raise SystemExit(1)

if __name__ == '__main__':
    run()
