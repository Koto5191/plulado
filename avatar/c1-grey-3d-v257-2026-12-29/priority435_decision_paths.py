import csv, collections
def rows(f):
    with open(f,newline='') as fh: return list(csv.DictReader(fh))
main=rows('priority418-seven-pairs-main-intermediate.csv')
chk=rows('priority418-seven-pairs-checker-intermediate.csv')
comp=rows('priority418-seven-pairs-comparison.csv')
assert len(comp)==7 and len(chk)==7
cnt=collections.Counter(r['pair_no'] for r in main)
assert all(cnt[str(i)]==6 for i in range(1,8)), cnt
out=[]
for c,k in zip(comp,chk):
    tests=[r['result'] for r in main if r['pair_no']==c['pair_no']]
    assert all(t in ('touch','none') for t in tests), tests
    out.append([c['pair_no'],c['face1'],c['face2'],';'.join(tests),'no proper edge test -> main touching_only','midpoint barycentric interior both -> checker proper_crossing',k['midpoint_bary_face1'],k['midpoint_bary_face2'],c['main_relation'],c['checker_relation'],'auto: 6 tests/pair counted, results touching/none, labels recorded','manual: code-path reading'])
with open('priority435-decision-paths.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['pair_no','face1','face2','main_edge_test_results','main_condition','checker_condition','midpoint_bary_face1','midpoint_bary_face2','main_label','checker_label','automatically_checked','individually_audited']); w.writerows(out)
print('decision paths recorded; main tests',len(main))
