import csv, ast
def rows(f):
    with open(f,newline='') as fh: return list(csv.DictReader(fh))
src=open('priority432_cross_consistency.py').read()
asserts=[n for n in ast.walk(ast.parse(src)) if isinstance(n,ast.Assert)]
d0=rows('priority430-dimension0-combinations.csv'); rc=rows('priority431-dimension0-recheck.csv')
d1=rows('priority428-endpoint-combinations.csv'); cases=rows('priority427-coverage-coordinates.csv')
seven=rows('priority420-seven-pairs-mapping.csv')
assert len(d0)==36 and len({r['position_ordered_pair'] for r in d0})==36
assert len(rc)==36 and [r['position_ordered_pair'] for r in d0]==[r['position_ordered_pair'] for r in rc]
assert len(d1)==25 and len({r['endpoint_ordered_pair'] for r in d1})==25
st={}
for r in d1: st[r['status']]=st.get(r['status'],0)+1
assert st=={'realizable':21,'impossible_by_geometry':4}, st
assert len(cases)==26
assert len(seven)==7
# seven rows: report actual columns/values scope without reclassifying
cols=list(seven[0].keys())
with open('priority433-checker-scope.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['area','automatically_checked_in_v238','not_automatically_checked_in_v238','v247_additional_check'])
    w.writerows([
    ['dimension0_36','row count, order correspondence, 33 verified, 3 impossible, bad pairs impossible','coordinate recomputation (done in v237, not v238)','duplicate check'],
    ['dimension1_25','row count only','21/4 breakdown, duplicates, per-pair attributes','duplicate and 21/4 breakdown assert'],
    ['v233_26','row count, dimension set -1/0/1/2','per-case geometry (done in v233)','none beyond count'],
    ['seven_pairs','row count only','per-pair dimension/position/endpoint attributes','columns recorded: '+';'.join(cols)],
    ['spec_terms','segment_interior/segment_endpoint/point_itself/lexicographic present','full mechanical spec-to-CSV matching','none; manual audit separate'],
    ['assert_count_v238',str(len(asserts)),'exit 0 does not prove unchecked items','scope separated in this table']])
print('checker scope recorded; v238 asserts',len(asserts),'seven cols',cols)
