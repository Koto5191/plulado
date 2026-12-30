import csv
def rows(f):
    with open(f,newline='') as fh: return list(csv.DictReader(fh))
seven=rows('priority420-seven-pairs-mapping.csv')
third=rows('priority419-third-path.csv')
assert len(seven)==7
out=[]
for r in seven:
    assert r['spec_dimension']=='1', r
    assert r['spec_relative_interior_position']=='interior/interior', r
    assert r['length_positive'] in ('True','true','1'), r
    out.append([r['case'],r['face1'],r['face2'],r['spec_dimension'],r['spec_relative_interior_position'],r['length_positive'],r['endpoint1_positions'],r['endpoint2_positions'],r['main_label'],r['checker_label'],'auto: dimension/position/length asserted','manual: endpoint attrs, labels vs v224/v225 records'])
with open('priority434-seven-pairs-correspondence.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['case','face1','face2','dimension','relative_interior','length_positive','endpoint1','endpoint2','main_label','checker_label','automatically_checked','individually_audited']); w.writerows(out)
print('seven pairs correspondence recorded', len(out), 'third rows', len(third))
