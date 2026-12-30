import csv
# case_id, A kind, B kind, expected_dimension, expected_position,
# expected_endpoint_attributes, specification_status, rationale
CASES = [
 ("C01","nondeg","nondeg",-1,"none","none","determined","disjoint triangles, empty common part"),
 ("C02","nondeg","nondeg",0,"vertex/vertex","none","determined","single shared vertex point"),
 ("C03","nondeg","nondeg",0,"vertex/edge","none","determined","vertex touches other edge at one point"),
 ("C04","nondeg","nondeg",0,"edge/edge","none","determined","edges touch at one point, no segment"),
 ("C05","nondeg","nondeg",1,"interior/interior","edge/edge;vertex/vertex","determined","v225 synthetic: positive segment, midpoint interior in both"),
 ("C06","nondeg","nondeg",1,"interior/boundary","edge/edge;vertex/edge","determined","coplanar edge portion lying inside other triangle"),
 ("C07","nondeg","nondeg",1,"boundary/boundary","vertex/vertex;vertex/vertex","determined","shared edge portion, segment in both boundaries"),
 ("C08","nondeg","nondeg",2,"area","none","determined","coplanar positive-area overlap polygon"),
 ("C09","nondeg","nondeg",2,"area","none","determined","coplanar containment, smaller triangle area"),
 ("C10","degenerate_segment","nondeg",-1,"none","none","determined","segment disjoint from triangle"),
 ("C11","degenerate_segment","nondeg",0,"segment_interior/interior","none","determined","segment pierces interior at one point"),
 ("C12","degenerate_segment","nondeg",0,"segment_endpoint/edge","none","determined","segment endpoint touches edge"),
 ("C13","degenerate_segment","nondeg",1,"segment_interior/interior","segment_endpoint/interior;segment_endpoint/interior","determined","whole degenerate segment inside triangle"),
 ("C14","degenerate_segment","nondeg",1,"segment_interior/interior","segment_interior/edge;segment_endpoint/interior","determined","segment partly inside, clipped by edge"),
 ("C15","degenerate_segment","nondeg",1,"segment_interior/boundary","segment_endpoint/edge;segment_endpoint/edge","determined","segment lying along triangle edge"),
 ("C16","degenerate_segment","degenerate_segment",0,"segment_interior/segment_interior","none","determined","segments cross at one interior point"),
 ("C17","degenerate_segment","degenerate_segment",1,"segment_interior/segment_interior","segment_endpoint/segment_interior;segment_interior/segment_endpoint","determined","collinear overlapping segments"),
 ("C18","degenerate_segment","degenerate_segment",-1,"none","none","determined","disjoint segments"),
 ("C19","degenerate_point","nondeg",0,"point_itself/interior","none","determined","coincident-vertex triangle inside other"),
 ("C20","degenerate_point","degenerate_segment",0,"point_itself/segment_interior","none","determined","point on segment interior"),
 ("C21","degenerate_point","degenerate_point",0,"point_itself/point_itself","none","determined","same point"),
 ("C22","nondeg","nondeg",1,"interior/interior","identical_endpoints","impossible_by_spec","dimension 1 requires positive length; identical endpoints give dimension 0"),
 ("C23","degenerate_point","nondeg",1,"point_itself/interior","point_itself/interior","impossible_by_spec","point_itself side cannot take part in dimension 1"),
 ("C24","degenerate_segment","nondeg",2,"area","none","impossible_by_spec","dimension 2 requires both non-degenerate"),
 ("C25","nondeg","nondeg",0,"interior/vertex","none","determined","vertex in other interior, coplanar touch point only if rest outside"),
 ("C26","degenerate_segment","degenerate_segment",0,"segment_endpoint/segment_endpoint","none","determined","segments meet at endpoints"),
]
with open('priority426-coverage-cases.csv','w',newline='') as fh:
    w=csv.writer(fh)
    w.writerow(['case_id','triangle_A','triangle_B','expected_dimension','expected_position','expected_endpoint_attributes','specification_status','geometric_rationale'])
    w.writerows(CASES)
dims={c[3] for c in CASES if c[6]=='determined'}
assert dims=={-1,0,1,2}, dims
kinds={(c[1],c[2]) for c in CASES}
assert ('nondeg','nondeg') in kinds and ('degenerate_segment','nondeg') in kinds and ('degenerate_segment','degenerate_segment') in kinds
assert any(c[6]=='impossible_by_spec' for c in CASES)
# seven pairs unchanged
with open('priority420-seven-pairs-mapping.csv',newline='') as fh:
    rows=list(csv.DictReader(fh))
assert len(rows)==7 and all(r['spec_dimension']=='1' and r['spec_relative_interior_position']=='interior/interior' for r in rows)
print(f'coverage cases {len(CASES)}; dimensions -1/0/1/2 covered; impossible combos {sum(1 for c in CASES if c[6]=="impossible_by_spec")}; seven pairs unchanged')
