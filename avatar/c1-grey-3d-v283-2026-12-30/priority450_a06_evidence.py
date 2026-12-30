import csv
def load(f): return list(csv.DictReader(open(f)))
def keyed(rows): return {(r["face1"],r["face2"]):r for r in rows}
geom=keyed(load("priority418-seven-pairs-geometry.csv")); comp=keyed(load("priority418-seven-pairs-comparison.csv"))
corr=keyed(load("priority434-seven-pairs-correspondence.csv")); mapping=keyed(load("priority420-seven-pairs-mapping.csv")); dec=keyed(load("priority435-decision-paths.csv"))
assert len(geom)==len(comp)==len(corr)==len(mapping)==len(dec)==7
lines=["# A06 individual evidence v257","","Automatic correspondence and individual reading are separate columns/records. Label correctness unresolved; formal adoption pending.","",
"Code conditions read individually: main classifier `priority413_exact_intersection.py` classify_points returns proper_crossing only if any of six seg_tri edge tests is 'proper', otherwise touching_only if any result exists. Checker `priority413_exact_intersection_check.py` classify_points returns proper_crossing when overlap interval lo<hi and reconstructed midpoint barycentric coordinates are strictly interior in both triangles, otherwise touching_only when lo==hi or midpoint not strictly interior both.",""]
rows=[]
for k in sorted(geom, key=lambda x:int(geom[x]["pair_no"])):
    g,c,r,m,d=geom[k],comp[k],corr[k],mapping[k],dec[k]
    lines.append(f"## Pair {g['pair_no']} faces {k[0]}/{k[1]}")
    lines.append(f"- v224 geometry endpoint1={g['overlap_endpoint1']} endpoint2={g['overlap_endpoint2']} midpoint={g['overlap_midpoint']}")
    for end in (1,2):
        for face in (1,2):
            lines.append(f"- endpoint{end} face{face}: v224 bary={g[f'endpoint{end}_bary_face{face}']} signs={g[f'endpoint{end}_bary_signs_face{face}']} position={g[f'endpoint{end}_position_face{face}']}; v224 comparison={c[f'endpoint{end}_position_face{face}']}; v240={r[f'endpoint{end}'].split('/')[face-1]}; v226={m[f'endpoint{end}_positions'].split('/')[face-1]}")
            rows.append([g["pair_no"],k[0],k[1],end,face,g[f"endpoint{end}_bary_signs_face{face}"],g[f"endpoint{end}_position_face{face}"],c[f"endpoint{end}_position_face{face}"],r[f"endpoint{end}"].split("/")[face-1],m[f"endpoint{end}_positions"].split("/")[face-1],"automatic_match","individual_read"])
    lines.append(f"- labels: v224 comparison main={c['main_relation']} checker={c['checker_relation']} edge_results={c['main_edge_results']}; v241 main_condition={d['main_condition']} checker_condition={d['checker_condition']} main_label={d['main_label']} checker_label={d['checker_label']}")
    lines.append("")
open("A06_EVIDENCE_v257.md","w").write("\n".join(lines))
with open("priority450-a06-evidence.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["pair_no","face1","face2","endpoint","face","v224_bary_signs","v224_position","v224_comparison","v240","v226","automatic_result","individual_status"]); w.writerows(rows)
print("a06 evidence 28")
