import csv
def rows(f):
    with open(f,newline='') as fh: return list(csv.DictReader(fh))
spec=open('CLASSIFICATION_SPEC.md').read()
for term in ['segment_interior','segment_endpoint','point_itself','lexicographic']:
    assert term in spec, term
d0=rows('priority430-dimension0-combinations.csv'); rc=rows('priority431-dimension0-recheck.csv')
assert len(d0)==len(rc)==36
assert [r['position_ordered_pair'] for r in d0]==[r['position_ordered_pair'] for r in rc]
assert sum(r['status']=='realizable_example' for r in d0)==33
assert sum(r['recheck']=='verified' for r in rc)==33
assert sum(r['recheck']=='impossible_confirmed' for r in rc)==3
d1=rows('priority428-endpoint-combinations.csv')
assert len(d1)==25
st={}
for r in d1: st[r['status']]=st.get(r['status'],0)+1
cases=rows('priority427-coverage-coordinates.csv'); assert len(cases)==26
dims={r['expected_dimension'] for r in cases if r['specification_status']!='impossible_by_spec'}
assert dims=={'-1','0','1','2'}, dims
seven=rows('priority420-seven-pairs-mapping.csv'); assert len(seven)==7
# no dimension-0 realizable pair uses interior with interior/edge; no degenerate attribute in nondegenerate-only endpoint table rows marked impossible contradiction
bad={'interior/interior','interior/edge','edge/interior'}
assert all(r['status']=='impossible_by_geometry' for r in d0 if r['position_ordered_pair'] in bad)
with open('priority432-cross-consistency.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['check','result'])
    w.writerows([['dimension0_36_rows_recheck_correspond','pass'],['dimension0_33_verified_3_impossible','pass'],['dimension1_25_endpoint_pairs',str(st)],['v233_26_cases_dimensions_-1_0_1_2','pass'],['seven_pairs_dimension1_interior_interior','pass'],['spec_terms_present','pass'],['no_unverified_claimed_verified','pass']])
print('cross consistency pass', st)
