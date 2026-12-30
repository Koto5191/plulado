import csv
from collections import Counter
def load(f): return list(csv.DictReader(open(f)))
base=load("priority428-endpoint-combinations.csv")
recheck=load("priority443-dimension1-recheck.csv")
imp=load("priority443-dimension1-impossible-review.csv")
cross=load("priority432-cross-consistency.csv")
rows=[]
def rec(check,result,detail):
    rows.append([check,result,detail]); assert result=="pass",(check,detail)
for name,data,key,exp in [("base25",base,"endpoint_ordered_pair",25),("recheck21",recheck,"endpoint_ordered_pair",21),("impossible4",imp,"endpoint_ordered_pair",4)]:
    keys=[r[key] for r in data]
    rec(name+"_rows_unique","pass" if len(data)==exp and len(set(keys))==exp else "fail",f"{len(data)} rows, {len(set(keys))} unique keys, no duplicates")
base_map={r["endpoint_ordered_pair"]:r for r in base}
rec_keys={r["endpoint_ordered_pair"] for r in recheck}; imp_keys={r["endpoint_ordered_pair"] for r in imp}
rec("dim1_partition","pass" if rec_keys|imp_keys==set(base_map) and not rec_keys&imp_keys else "fail","21+4 partition 25, no missing/extra/overlap")
rec("dim1_evidence_direct_ordered","pass" if all(base_map[r["endpoint_ordered_pair"]]["evidence"]==r["endpoint1_attributes"]+";"+r["endpoint2_attributes"] for r in recheck) else "fail","evidence string equals endpoint1;endpoint2 attributes in order for all 21")
rec("dim1_impossible_correspondence","pass" if all(base_map[r["endpoint_ordered_pair"]]["status"]=="impossible_by_geometry" and r["status"]=="verified_individual" and r["method"]=="extension_contradiction" and r["geometric_reason"] for r in imp) else "fail","4 impossible status/method/reason correspond")
names=[r["check"] for r in cross]
rec("cross7_record_names_unique","pass" if len(cross)==7 and len(set(names))==7 else "fail","7 record names unique")
# record vs source revalidation separation
source_status={
 "dimension0_36_rows_recheck_correspond":"source_rechecked_v251",
 "dimension0_33_verified_3_impossible":"source_rechecked_v251",
 "dimension1_25_endpoint_pairs":"source_rechecked_v252_v253",
 "v233_26_cases_dimensions_-1_0_1_2":"source_rechecked_v251",
 "seven_pairs_dimension1_interior_interior":"source_rechecked_v251",
 "spec_terms_present":"record_only_unconfirmed_source",
 "no_unverified_claimed_verified":"record_only_unconfirmed_source",
}
for r in cross:
    rows.append(["cross7_source_"+r["check"],source_status[r["check"]],"record result: "+r["result"]])
with open("priority446-record-strength.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["check","result","detail"]); w.writerows(rows)
print("record strength",len(rows),"rows")
