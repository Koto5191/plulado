import csv
def load(f): return list(csv.DictReader(open(f)))
corr=load("priority434-seven-pairs-correspondence.csv")
geom=load("priority418-seven-pairs-geometry.csv")
comp=load("priority418-seven-pairs-comparison.csv")
mapping=load("priority420-seven-pairs-mapping.csv")
decision=load("priority435-decision-paths.csv")
rows=[]
def rec(check,result,detail):
    rows.append([check,result,detail]); assert result=="pass",(check,detail)
for name,data in [("correspondence",corr),("geometry",geom),("comparison",comp),("mapping",mapping),("decision",decision)]:
    pairs=[(r["face1"],r["face2"]) for r in data]
    rec(name+"_7_unique_ordered","pass" if len(data)==7 and len(set(pairs))==7 else "fail",f"{len(data)} rows, {len(set(pairs))} unique ordered face pairs")
base=[(r["face1"],r["face2"]) for r in corr]
for name,data in [("geometry",geom),("comparison",comp),("mapping",mapping),("decision",decision)]:
    rec(name+"_order_matches","pass" if [(r["face1"],r["face2"]) for r in data]==base else "fail","ordered face pairs identical to v240 correspondence")
for i,r in enumerate(corr):
    g,m,c,d=geom[i],mapping[i],comp[i],decision[i]
    ep1=g["endpoint1_position_face1"]+"/"+g["endpoint1_position_face2"]
    ep2=g["endpoint2_position_face1"]+"/"+g["endpoint2_position_face2"]
    ok=(r["dimension"]=="1" and m["spec_dimension"]=="1" and r["relative_interior"]=="interior/interior"
        and m["spec_relative_interior_position"]=="interior/interior" and r["length_positive"]=="true" and m["length_positive"]=="true"
        and g["midpoint_position_face1"]=="interior" and g["midpoint_position_face2"]=="interior"
        and r["endpoint1"]==ep1==m["endpoint1_positions"] and r["endpoint2"]==ep2==m["endpoint2_positions"]
        and r["main_label"]==c["main_relation"]==m["main_label"]==d["main_label"]=="touching_only"
        and r["checker_label"]==c["checker_relation"]==m["checker_label"]==d["checker_label"]=="proper_crossing")
    rec(r["case"]+"_all_fields","pass" if ok else "fail",f"dim1 interior/interior positive endpoints {ep1} {ep2} labels touching_only/proper_crossing")
rows.append(["label_correctness","unresolved","record correspondence checked; which label is correct is not decided"])
rows.append(["automatic_vs_individual","separated","automatic: this CSV correspondence; individual: code-path reading and geometric interpretation remain individual"])
with open("priority447-a06-seven-pairs.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["check","result","detail"]); w.writerows(rows)
print("a06 seven pairs",len(rows),"rows")
