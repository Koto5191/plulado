import csv

def load(fn):
    rows = [(int(r['main_face']), int(r['nonmain_face'])) for r in csv.DictReader(open(fn))]
    return rows, set(rows)

new_rows = list(csv.DictReader(open('priority413-intersection.csv')))
proper = {(int(r['main_face']), int(r['nonmain_face']))
          for r in new_rows if r['relation'] == 'proper_crossing'}
any_hit = {(int(r['main_face']), int(r['nonmain_face']))
           for r in new_rows if r['relation'] != 'no_intersection'}
cand_rows, cand = load('priority413-candidates.csv')

out = []
for name, fn, ref in [
        ('cross_hits_vs_proper', 'cross-hits.csv', proper),
        ('sweep_hits_vs_proper', 'sweep-hits.csv', proper),
        ('sat_hits_vs_proper', 'sat-hits.csv', proper),
        ('cross_hits_vs_any_intersection', 'cross-hits.csv', any_hit),
        ('sweep_candidates_vs_aabb_candidates', 'sweep-candidates.csv', cand)]:
    rows, s = load(fn)
    out.append((name, len(rows), len(s), len(rows) - len(s),
                len(ref - s), len(s - ref), len(ref & s)))
with open('priority413-old-comparison.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['comparison', 'old_rows', 'old_unique', 'old_duplicates',
                'new_only', 'old_only', 'common'])
    w.writerows(out)
for r in out:
    print(r)
