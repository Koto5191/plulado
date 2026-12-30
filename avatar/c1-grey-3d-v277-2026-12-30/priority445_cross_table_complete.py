import csv
from collections import Counter
def load(f): return list(csv.DictReader(open(f)))
dim1=load("priority428-endpoint-combinations.csv")
recheck=load("priority443-dimension1-recheck.csv")
imp=load("priority443-dimension1-impossible-review.csv")
cross=load("priority432-cross-consistency.csv")
rows=[]
def rec(check,result,detail):
    rows.append([check,result,detail]); assert result=="pass",(check,detail)
base={r["endpoint_ordered_pair"]:r for r in dim1}
rec_rows={r["endpoint_ordered_pair"]:r for r in recheck}
imp_rows={r["endpoint_ordered_pair"]:r for r in imp}
rec("dim1_25_correspondence","pass" if len(base)==25 and set(rec_rows)|set(imp_rows)==set(base) and not set(rec_rows)&set(imp_rows) else "fail",f"base 25, recheck {len(rec_rows)}, impossible {len(imp_rows)}, no overlap/missing")
rec("dim1_21_status","pass" if all(base[p]["status"]=="realizable" and r["status"]=="verified" and r["dimension"]=="1" for p,r in rec_rows.items()) else "fail","21 realizable/verified/dimension1")
rec("dim1_21_endpoint_attributes","pass" if all(r["endpoint_ordered_pair"] in (r["endpoint1_attributes"],r["endpoint2_attributes"]) for r in rec_rows.values()) else "fail","ordered pair appears as endpoint1 or endpoint2 attributes for all 21 (19 at endpoint1, 2 at endpoint2)")
rec("dim1_21_evidence_abswap","pass" if all(r["existing_evidence_match"]=="exact" and r["ab_swap"]=="exact" for r in rec_rows.values()) else "fail","existing evidence and A/B swap exact for all 21")
rec("dim1_4_impossible","pass" if all(base[p]["status"]=="impossible_by_geometry" and r["status"]=="verified_individual" and r["method"]=="extension_contradiction" for p,r in imp_rows.items()) else "fail","4 impossible_by_geometry with individual extension review")
names=[r["check"] for r in cross]
rec("cross_7_names_unique","pass" if len(cross)==7 and len(set(names))==7 else "fail",";".join(names))
expected={"dimension0_36_rows_recheck_correspond":"pass","dimension0_33_verified_3_impossible":"pass","dimension1_25_endpoint_pairs":"{'realizable': 21, 'impossible_by_geometry': 4}","v233_26_cases_dimensions_-1_0_1_2":"pass","seven_pairs_dimension1_interior_interior":"pass","spec_terms_present":"pass","no_unverified_claimed_verified":"pass"}
rec("cross_7_results_individual","pass" if {r["check"]:r["result"] for r in cross}==expected else "fail","all 7 check names and results match expected individually")
with open("priority445-cross-table-complete.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["check","result","detail"]); w.writerows(rows)
print("cross table complete",len(rows),"pass")
