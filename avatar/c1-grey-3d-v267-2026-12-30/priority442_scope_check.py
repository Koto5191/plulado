import csv
# item_id, scope, status, evidence_version, evidence_file, method, auto_or_individual, remaining, disposition
rows=[
 ("A01","classification cases v233 26 coordinate cases","confirmed","v233","priority427-coverage-coordinates.csv","exact rational recomputation vs expected","automatic","does not prove completeness for all configurations","complete_in_scope"),
 ("A02","dimension0 combinations 36","confirmed","v234-v237","priority430-dimension0-combinations.csv;priority431-dimension0-recheck.csv","33 realizable examples recomputed both orders; 3 impossible_by_geometry","automatic","impossibility reasons are geometric argument, not enumeration proof","complete_in_scope"),
 ("A03","dimension1 endpoint combinations 25","confirmed","v234","priority428-endpoint-combinations.csv","21 realizable coordinate examples; 4 impossible_by_geometry","automatic","full two-endpoint sequence not re-verified by second implementation","complete_in_scope"),
 ("A04","cross-table consistency v238","partially_confirmed","v238","priority432-cross-consistency.csv","checker asserts counts/terms","automatic","priority432 does not assert every per-row attribute","hold_judgment"),
 ("A05","checker scope v239","confirmed","v239","priority433-checker-scope.csv","assert inventory; automatic vs individual separated","automatic_and_individual","seven-pair per-row attributes not auto-reverified there","complete_in_scope"),
 ("A06","seven pairs correspondence v240","partially_confirmed","v240","priority434-seven-pairs-correspondence.csv","dimension/position/length asserted; endpoint attrs and labels transcribed","automatic_and_individual","endpoint/label correspondence was individual audit","hold_judgment"),
 ("A07","main decision path 42 edge tests","confirmed","v241-v242","priority435-decision-paths.csv;priority436-decision-recheck.csv","6 tests per pair, all touch/none, proper 0","automatic_and_individual","code-condition correspondence was individual audit","complete_in_scope"),
 ("A08","checker midpoint barycentric interior","confirmed","v241-v243","priority437-bary-rederive.csv","14 coefficient sets re-derived from OBJ, positive, sum 1, exact match","automatic","none for these 7 pairs","complete_in_scope"),
 ("A09","common segment endpoints from OBJ","confirmed","v244","priority438-endpoint-rederive.csv","exact edge/plane intersection re-derivation, endpoints/midpoint exact","automatic","record matching originally by row order; fixed in v245","complete_in_scope"),
 ("A10","key matching pair_no/face1/face2","confirmed","v245","priority439-key-match.csv","pair_no-keyed dicts, key sets 1-7, face ids identical","automatic","numeric values not directly compared there; fixed in v246-v247","complete_in_scope"),
 ("A11","endpoint/midpoint numeric key compare","confirmed","v246","priority440-numeric-key-compare.csv","rational endpoint/midpoint comparison by pair_no","automatic","bary_match field not inspected there; fixed in v247","complete_in_scope"),
 ("A12","bary_match automatic check both triangles","confirmed","v247","priority441-bary-match-check.csv","bary_match exact plus barycentric exact/positive/sum1 by pair_no","automatic","endpoint CSV holds result string, not coefficient values","complete_in_scope"),
 ("A13","seven label mismatch touching_only vs proper_crossing","unresolved","v223-v247","priority420-seven-pairs-mapping.csv","geometric dimension1 interior/interior; labels differ on all 7","automatic_and_individual","which label is correct is not decided","additional_audit_needed"),
 ("A14","classification system formal adoption","out_of_scope","v226-v247","CLASSIFICATION_SPEC.md","specification clarified; adoption not declared","individual","formal adoption pending","hold_judgment"),
 ("A15","whole-model safety / cause / intent / repair","unconfirmed","v223-v247","AUDIT_SUMMARY.md","no cause/intent/repair assertion made","individual","cause, intent, repair direction unconfirmed","additional_audit_needed"),
 ("A16","run.log exit 0 meaning","confirmed","v223-v247","run.log","step144 CANDIDATE_SET_MATCH is candidate-set agreement only","automatic","exit 0 does not prove label agreement or system correctness","complete_in_scope"),
]
with open("priority442-remaining-audit-register.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["item_id","scope","status","evidence_version","evidence_file","method","auto_or_individual","remaining","disposition"]); w.writerows(rows)
# Read back the saved register CSV and verify it as saved.
from collections import Counter
saved=list(csv.DictReader(open("priority442-remaining-audit-register.csv")))
assert len(saved)==16
assert [r["item_id"] for r in saved]==[f"A{i:02d}" for i in range(1,17)]
assert all(all(v.strip() for v in r.values()) for r in saved)
assert {r["status"] for r in saved}<={"confirmed","partially_confirmed","unconfirmed","unresolved","out_of_scope"}
assert {r["disposition"] for r in saved}<={"complete_in_scope","hold_judgment","additional_audit_needed"}
c=Counter(r["status"] for r in saved); d=Counter(r["disposition"] for r in saved)
assert c==Counter({"confirmed":11,"partially_confirmed":2,"unconfirmed":1,"unresolved":1,"out_of_scope":1}), c
assert d==Counter({"complete_in_scope":11,"hold_judgment":3,"additional_audit_needed":2}), d
assert [r for r in saved if r["item_id"]=="A07"][0]["auto_or_individual"]=="automatic_and_individual"
m=list(csv.DictReader(open("priority420-seven-pairs-mapping.csv")))
assert len(m)==7 and all(r["main_label"]=="touching_only" and r["checker_label"]=="proper_crossing" for r in m)
with open("priority442-scope-check.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["check","result"])
    w.writerow(["register_rows_read_back",len(saved)]); w.writerow(["status_counts",dict(c)]); w.writerow(["disposition_counts",dict(d)])
    w.writerow(["seven_pairs_label_mismatch_all_7","verified"]); w.writerow(["status","verified"])
print("remaining audit register read back",len(saved),dict(c),dict(d))
