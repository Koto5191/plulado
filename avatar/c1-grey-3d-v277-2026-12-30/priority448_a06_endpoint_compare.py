import csv
def load(f): return list(csv.DictReader(open(f)))
corr=load("priority434-seven-pairs-correspondence.csv")
geom=load("priority418-seven-pairs-geometry.csv")
comp=load("priority418-seven-pairs-comparison.csv")
mapping=load("priority420-seven-pairs-mapping.csv")
rows=[]
for i in range(7):
    for end in (1,2):
        for face in (1,2):
            col=f"endpoint{end}_position_face{face}"
            comp_val=comp[i][col]; geom_val=geom[i][col]
            corr_val=corr[i][f"endpoint{end}"].split("/")[face-1]
            map_val=mapping[i][f"endpoint{end}_positions"].split("/")[face-1]
            ok=comp_val==geom_val==corr_val==map_val
            rows.append([corr[i]["case"],corr[i]["face1"],corr[i]["face2"],end,face,comp_val,geom_val,corr_val,map_val,"pass" if ok else "fail","automatic","individual_not_completed"])
            assert ok
assert len(rows)==28
with open("priority448-a06-endpoint-compare.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["case","face1","face2","endpoint","face","comparison_record","geometry_record","v240_record","v226_record","automatic_result","automatic_scope","individual_status"]); w.writerows(rows)
print("a06 endpoint compare 28 pass")
