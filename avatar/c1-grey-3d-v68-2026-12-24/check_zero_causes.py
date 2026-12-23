import numpy as np,csv
V=[];F=[]
for l in open('c1-grey-3d-v68.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V);rows=[]
for i,f in enumerate(F):
 a,b,c=V[f]
 if np.linalg.norm(np.cross(b-a,c-a))/2==0:
  cat='A' if len(set(f))<3 else 'B' if len({tuple(x) for x in V[f]})<3 else 'C'
  rows.append([i,f[0],f[1],f[2],cat])
print(len(rows),{k:sum(r[4]==k for r in rows) for k in 'ABC'})
with open('zero-area-causes.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow(['face','v1','v2','v3','cause']);w.writerows(rows)
