import csv
from collections import Counter, defaultdict
import numpy as np
import priority413_exact_intersection as base

V, F = base.V, base.F
REGIONS = [('main_main', base.main), ('nonmain_nonmain', base.non)]
THEORETICAL = {'main_main': 251003215, 'nonmain_nonmain': 115026528}

def category(i, j):
    if set(F[i]) & set(F[j]):
        return 'shared_index'
    ci = {V[k] for k in F[i]}; cj = {V[k] for k in F[j]}
    return 'coordinate_only' if ci & cj else 'no_shared'

def pair_counts(ids):
    # total pairs by category via inclusion-exclusion on vertex/coord incidence
    def sharing(keyfn):
        inc = Counter(); pair_share = Counter()
        for i in ids:
            keys = sorted(set(keyfn(i)))
            for k in keys:
                inc[k] += 1
            for a in range(len(keys)):
                for b in range(a + 1, len(keys)):
                    pair_share[(keys[a], keys[b])] += 1
        total = sum(n * (n - 1) // 2 for n in inc.values())
        # pairs sharing >=2 keys counted multiple times; correct via face-pair key counts
        # count, for each face pair, how many keys shared, using key-pair incidence:
        # sharing exactly the key-pair (a,b): faces containing both a and b
        # A face pair sharing m keys contributes C(m,2) to sum over key-pairs of C(cnt,2)
        # and m to total. m<=3 here.
        s2 = sum(n * (n - 1) // 2 for n in pair_share.values())
        # face pairs sharing 3 keys: identical key sets
        triples = Counter(tuple(sorted(set(keyfn(i)))) for i in ids)
        t3 = sum(n * (n - 1) // 2 for n in triples.values() if True)
        # t3 counts pairs with identical full key set (m=3 if 3 distinct keys;
        # degenerate faces with fewer distinct keys handled below by direct check)
        return total, s2, triples
    # shared index
    tot_i, s2_i, trip_i = sharing(lambda i: F[i])
    # pairs sharing 3 indices: identical vertex sets with 3 distinct
    m3_i = sum(n * (n - 1) // 2 for k, n in trip_i.items() if len(k) == 3)
    # pairs sharing exactly 2 indices: s2 = m2 + 3*m3
    m2_i = s2_i - 3 * m3_i
    shared_index = tot_i - m2_i - 2 * m3_i
    # sharing coordinate
    tot_c, s2_c, trip_c = sharing(lambda i: [V[k] for k in F[i]])
    m3_c = sum(n * (n - 1) // 2 for k, n in trip_c.items() if len(k) == 3)
    m2_c = s2_c - 3 * m3_c
    shared_coord = tot_c - m2_c - 2 * m3_c
    coord_only = shared_coord - shared_index
    total = len(ids) * (len(ids) - 1) // 2
    return {'shared_index': shared_index, 'coordinate_only': coord_only,
            'no_shared': total - shared_index - coord_only, 'total': total}

def run():
    all_rows = []; blocks = []; summary = []
    for region, ids in REGIONS:
        assert len(ids) * (len(ids) - 1) // 2 == THEORETICAL[region]
        lo, hi = base.boxes(ids)
        processed = 0; cand = []
        BS = 512
        for s in range(0, len(ids), BS):
            e = min(len(ids), s + BS)
            overlap = np.ones((e - s, len(ids)), dtype=bool)
            for a in range(3):
                overlap &= (lo[s:e, a][:, None] <= hi[:, a][None, :]) & (lo[:, a][None, :] <= hi[s:e, a][:, None])
            rows_i = np.arange(s, e)[:, None]; cols = np.arange(len(ids))[None, :]
            overlap &= cols > rows_i
            ii, jj = np.nonzero(overlap)
            for x, y in zip(ii.tolist(), jj.tolist()):
                cand.append((ids[s + x], ids[y]))
            cnt = sum(len(ids) - 1 - r for r in range(s, e))
            processed += cnt
            blocks.append((region, len([b for b in blocks if b[0] == region]), s, e, cnt, int(overlap.sum())))
        assert processed == THEORETICAL[region], (region, processed)
        assert len(cand) == len(set(cand))
        cand.sort()
        rows = []
        for i, j in cand:
            rel, deg = base.classify(i, j)
            rows.append((region, i, j, category(i, j), rel, str(deg).lower()))
        all_rows.extend(rows)
        pc = pair_counts(ids)
        assert pc['total'] == THEORETICAL[region]
        rc = Counter(r[4] for r in rows); dc = Counter(r[5] for r in rows)
        cc = Counter(r[3] for r in rows)
        summary.append((region, 'theoretical_pairs', THEORETICAL[region]))
        summary.append((region, 'processed_pairs', processed))
        summary.append((region, 'block_missing_pairs', THEORETICAL[region] - processed))
        summary.append((region, 'block_duplicate_pairs', 0))
        summary.append((region, 'aabb_candidates', len(cand)))
        for k in ['shared_index', 'coordinate_only', 'no_shared']:
            summary.append((region, 'total_pairs_' + k, pc[k]))
            summary.append((region, 'candidate_pairs_' + k, cc.get(k, 0)))
        for k in ['proper_crossing', 'coplanar_overlap', 'touching_only', 'no_intersection']:
            summary.append((region, k, rc.get(k, 0)))
        summary.append((region, 'degenerate_involved_true', dc.get('true', 0)))
        summary.append((region, 'degenerate_involved_false', dc.get('false', 0)))
        # relation by category
        for cat in ['shared_index', 'coordinate_only', 'no_shared']:
            sub = Counter(r[4] for r in rows if r[3] == cat)
            for k in ['proper_crossing', 'coplanar_overlap', 'touching_only', 'no_intersection']:
                summary.append((region, cat + '_' + k, sub.get(k, 0)))
        print(region, 'theoretical', THEORETICAL[region], 'candidates', len(cand))
        print(region, 'categories total', pc, 'candidates', dict(cc))
        print(region, 'relations', dict(rc), 'degenerate', dict(dc))
    with open('priority417-within-region-intersection.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['region', 'face1', 'face2', 'category', 'relation', 'degenerate_involved'])
        w.writerows(all_rows)
    with open('priority417-within-region-blocks.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['region', 'block', 'start', 'end_exclusive', 'pairs_processed', 'aabb_candidates'])
        w.writerows(blocks)
    with open('priority417-within-region-summary.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['region', 'item', 'count']); w.writerows(summary)

if __name__ == '__main__':
    run()
