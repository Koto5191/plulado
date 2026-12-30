import csv
spec=open('CLASSIFICATION_SPEC.md').read(); code=open('priority432_cross_consistency.py').read()
terms=['segment_interior','segment_endpoint','point_itself','lexicographic']
assert all(t in spec for t in terms)
assert "for term in ['segment_interior','segment_endpoint','point_itself','lexicographic']" in code
assert "['no_unverified_claimed_verified','pass']" in code
rows=[["spec_terms_present","source_confirmed","priority432 asserts four terms in CLASSIFICATION_SPEC.md"],
["no_unverified_claimed_verified","source_unconfirmed","priority432 writes pass without a corresponding assert or input check"],
["A04_automatic","pass_v253","dimension1 25 row correspondence"],
["A04_individual","not_completed","separated"]]
with open('priority452-a04-source.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['item','status','basis']); w.writerows(rows)
open('A04_SOURCE_v259.md','w').write('# A04 source v259\n\nspec_terms_present: source confirmed. priority432_cross_consistency.py asserts segment_interior, segment_endpoint, point_itself, lexicographic in CLASSIFICATION_SPEC.md.\n\nno_unverified_claimed_verified: source unconfirmed. priority432 writes pass in output rows without a corresponding assert or input-file check for that claim. Record pass is not verification.\n\nA04 automatic, source, and individual confirmation are separated. Individual confirmation not completed. Label correctness unresolved; formal adoption pending.\n')
print('a04 source')
