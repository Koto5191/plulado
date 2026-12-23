import numpy as np,csv
from collections import defaultdict
V=[];F=[]
for l in open('/home/hatch/workspace/plulado-avatar/c1-grey-3d-v28-2026-12-24/c1-grey-3d-v28.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 elif l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V);F=np.array(F)
main=[i for i,f in enumerate(F) if f.max()<11205]
print('main faces',len(main))
tri=V[F]
mn=tri.min(1);mx=tri.max(1)
cell=0.1;grid=defaultdict(list)
for i in main:
 for x in range(int(mn[i,0]//cell),int(mx[i,0]//cell)+1):
  for y in range(int(mn[i,1]//cell),int(mx[i,1]//cell)+1):
   for z in range(int(mn[i,2]//cell),int(mx[i,2]//cell)+1):
    grid[(x,y,z)].append(i)
pairs=set()
for v in grid.values():
 for a in range(len(v)):
  for b in range(a+1,len(v)):
   i,j=v[a],v[b]
   if len(set(F[i])&set(F[j]))==0:pairs.add((min(i,j),max(i,j)))
print('candidate pairs',len(pairs))
# segment-triangle
def seg_tri(p,q,t):
 d=q-p;e1=t[1]-t[0];e2=t[2]-t[0];h=np.cross(d,e2);a=np.dot(e1,h)
 if abs(a)<1e-12:return False
 f=1/a;s=p-t[0];u=f*np.dot(s,h)
 if u<0 or u>1:return False
 qq=np.cross(s,e1);v=f*np.dot(d,qq)
 if v<0 or u+v>1:return False
 tt=f*np.dot(e2,qq);return 0<tt<1
hits=[]
for i,j in pairs:
 ti,tj=tri[i],tri[j]
 ok=False
 for a in range(3):
  if seg_tri(ti[a],ti[(a+1)%3],tj):ok=True;break
  if seg_tri(tj[a],tj[(a+1)%3],ti):ok=True;break
 if ok:hits.append((i,j))
print('intersecting',len(hits),hits[:20])
with open('/home/hatch/workspace/plulado-avatar/c1-grey-3d-v28-2026-12-24/c1-grey-3d-v28-intersections.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['face1','face2'])
 for h in hits:w.writerow(h)
