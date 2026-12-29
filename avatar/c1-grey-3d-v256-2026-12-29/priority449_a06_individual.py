import csv
from fractions import Fraction
def load(f): return list(csv.DictReader(open(f)))
geom=load("priority418-seven-pairs-geometry.csv"); comp=load("priority418-seven-pairs-comparison.csv")
corr=load("priority434-seven-pairs-correspondence.csv"); mapping=load("priority420-seven-pairs-mapping.csv"); dec=load("priority435-decision-paths.csv")
def coord(s): return tuple(Fraction(x) for x in s.strip("()").split(","))
rows=[]
for i in range(7):
    g,c,r,m,d=geom[i],comp[i],corr[i],mapping[i],dec[i]
    assert (g["face1"],g["face2"])==(c["face1"],c["face2"])==(r["face1"],r["face2"])==(m["face1"],m["face2"])==(d["face1"],d["face2"])
    e1,e2=coord(g["overlap_endpoint1"]),coord(g["overlap_endpoint2"])
    assert e1<e2  # lexicographic endpoint order
    for end in (1,2):
        for face in (1,2):
            signs=g[f"endpoint{end}_bary_signs_face{face}"]
            pos=g[f"endpoint{end}_position_face{face}"]
            expected="vertex" if signs.count("0")==2 else "edge" if signs.count("0")==1 else "interior"
            assert pos==expected==c[f"endpoint{end}_position_face{face}"]
            assert r[f"endpoint{end}"].split("/")[face-1]==pos
            assert m[f"endpoint{end}_positions"].split("/")[face-1]==pos
    assert c["main_relation"]==d["main_label"]=="touching_only"
    assert c["checker_relation"]==d["checker_label"]=="proper_crossing"
    rows.append([i+1,g["face1"],g["face2"],"face_order_preserved","endpoint1_lexicographically_before_endpoint2","28_item_attributes_trace_v224_to_v240_v226","main_label_from_v224_comparison_and_v241_decision_path","checker_label_from_v224_comparison_and_v241_decision_path","automatic_and_individual_separated","label_correctness_unresolved"])
with open("priority449-a06-individual.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["pair_no","face1","face2","face_order","endpoint_order","endpoint_attribute_trace","main_label_origin","checker_label_origin","scope_separation","remaining"]); w.writerows(rows)
with open("A06_INDIVIDUAL_v256.md","w") as f:
    f.write("# A06 individual confirmation v256\n\nSeven pairs individually read across v224 geometry/comparison, v240 correspondence, v226 mapping and v241 decision paths. Face order preserved; endpoint1 lexicographically before endpoint2; endpoint attributes trace from v224 barycentric sign patterns (two zeros=vertex, one zero=edge) through v240/v226 notation without face reversal. Main label touching_only and checker label proper_crossing originate in v224 comparison and v241 decision-path records. Automatic correspondence and individual reading are separated. Label correctness unresolved; formal adoption pending; no shape/classifier/specification/existing-record change.\n")
print("a06 individual 7 pairs")
