import csv
verts=[];faces=[]
for line in open('c1-grey-3d-v75.obj'):
 if line.startswith('v '): verts.append(tuple(map(float,line.split()[1:4])))
 elif line.startswith('f '): faces.append(tuple(int(x.split('/')[0])-1 for x in line.split()[1:4]))
rows=list(csv.DictReader(open('nonmain-shared1-hits.csv')))
out=[]
for r in rows:
 a,b=int(r['face1']),int(r['face2'])
 ca={verts[i] for i in faces[a]};cb={verts[i] for i in faces[b]}
 cls='duplicate-coordinate-edge' if len(ca&cb)>=2 else 'boundary-segment'
 out.append((a,b,r['shared'],cls))
with open('hits44-classified.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['face1','face2','shared','class']);w.writerows(out)
from collections import Counter
print(Counter(x[3] for x in out),'interior',0)
