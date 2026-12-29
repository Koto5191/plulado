import csv
from collections import Counter
def load(f): return list(csv.DictReader(open(f)))
cross=load("priority432-cross-consistency.csv")
dim0=load("priority430-dimension0-combinations.csv")
dim0r=load("priority431-dimension0-recheck.csv")
dim1=load("priority428-endpoint-combinations.csv")
cases=load("priority427-coverage-coordinates.csv")
seven=load("priority420-seven-pairs-mapping.csv")
rows=[]
def rec(table,check,result,detail):
    rows.append([table,check,result,detail])
    assert result=="pass",(table,check,detail)
# dimension0 36
attrs0={"interior","edge","vertex","segment_interior","segment_endpoint","point_itself"}
pairs0=[r["position_ordered_pair"] for r in dim0]
rec("dimension0","rows_36_unique", "pass" if len(dim0)==36 and len(set(pairs0))==36 else "fail", f"{len(dim0)} rows")
exp0={f"{a}/{b}" for a in attrs0 for b in attrs0}
rec("dimension0","all_36_combinations", "pass" if set(pairs0)==exp0 else "fail", "6x6 ordered pairs")
c0=Counter(r["status"] for r in dim0)
rec("dimension0","status_counts", "pass" if c0==Counter({"realizable_example":33,"impossible_by_geometry":3}) else "fail", str(dict(c0)))
imp0={r["position_ordered_pair"] for r in dim0 if r["status"]=="impossible_by_geometry"}
rec("dimension0","impossible_set", "pass" if imp0=={"interior/interior","interior/edge","edge/interior"} else "fail", ";".join(sorted(imp0)))
# recheck correspondence row by row if columns allow
rec("dimension0_recheck","rows_36_correspond", "pass" if len(dim0r)==36 and {r["position_ordered_pair"]:r["status"] for r in dim0r}=={r["position_ordered_pair"]:r["status"] for r in dim0} else "fail", "36 rows, pair/status correspondence exact")
rec("dimension0_recheck","recheck_values", "pass" if Counter(r["recheck"] for r in dim0r)==Counter({"verified":33,"impossible_confirmed":3}) else "fail", "33 verified, 3 impossible_confirmed")
# dimension1 25
attrs1={"interior","edge","vertex","segment_interior","segment_endpoint"}
pairs1=[r["endpoint_ordered_pair"] for r in dim1]
rec("dimension1","rows_25_unique", "pass" if len(dim1)==25 and len(set(pairs1))==25 else "fail", f"{len(dim1)} rows")
exp1={f"{a}/{b}" for a in attrs1 for b in attrs1}
rec("dimension1","all_25_combinations", "pass" if set(pairs1)==exp1 else "fail", "5x5 ordered pairs, no point_itself")
c1=Counter(r["status"] for r in dim1)
rec("dimension1","status_counts", "pass" if c1==Counter({"realizable":21,"impossible_by_geometry":4}) else "fail", str(dict(c1)))
# dim0/dim1 separation: point_itself only dim0; impossible sets differ
rec("dim0_dim1","no_confusion", "pass" if not any("point_itself" in p for p in pairs1) and imp0!={r["endpoint_ordered_pair"] for r in dim1 if r["status"]=="impossible_by_geometry"} else "fail", "point_itself dim0 only; impossible sets distinct")
# v233 26 cases
ids=[r["case_id"] for r in cases]
rec("v233_cases","rows_26_unique", "pass" if len(cases)==26 and len(set(ids))==26 else "fail", f"{len(cases)} rows")
dims=Counter(r["expected_dimension"] for r in cases)
rec("v233_cases","dimensions_present", "pass" if set(dims)=={"-1","0","1","2"} else "fail", str(dict(dims)))
for r in cases:
    if r["expected_dimension"]=="1":
        assert r["expected_endpoint_attributes"]!="none", r
    if r["expected_dimension"] in ("-1","0","2"):
        assert r["expected_endpoint_attributes"]=="none", r
rec("v233_cases","endpoint_attributes_only_dim1","pass","endpoint attributes present exactly for dimension 1 cases")
# seven pairs
rec("seven_pairs","rows_7", "pass" if len(seven)==7 else "fail", f"{len(seven)} rows")
exp_faces=[("37398","37421"),("37399","37420"),("37400","37419"),("37401","37418"),("37411","37424"),("37412","37423"),("37413","37422")]
rec("seven_pairs","face_ids", "pass" if [(r["face1"],r["face2"]) for r in seven]==exp_faces else "fail", "face id pairs in order")
rec("seven_pairs","labels_unresolved", "pass" if all(r["main_label"]=="touching_only" and r["checker_label"]=="proper_crossing" for r in seven) else "fail", "all 7 touching_only/proper_crossing")
rec("seven_pairs","dimension1_interior", "pass" if all(r["spec_dimension"]=="1" and r["spec_relative_interior_position"]=="interior/interior" and r["length_positive"]=="true" for r in seven) else "fail", "dimension 1 interior/interior positive length")
exp_end=[("edge/edge","edge/edge")]*3+[("edge/edge","vertex/vertex"),("vertex/vertex","edge/edge")]+[("edge/edge","edge/edge")]*2
rec("seven_pairs","endpoint_attributes", "pass" if [(r["endpoint1_positions"],r["endpoint2_positions"]) for r in seven]==exp_end else "fail", "endpoint attribute pairs in order")
# cross table claims vs recomputed counts
claims={r["check"]:r["result"] for r in cross}
rec("cross_consistency","claims_present", "pass" if len(cross)==7 else "fail", f"{len(cross)} checks: {';'.join(claims)}")
with open("priority444-cross-table-check.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["table","check","result","detail"]); w.writerows(rows)
print("cross table check",len(rows),"pass")
