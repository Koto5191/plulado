import numpy as np
from collections import defaultdict
V=[];F=[]
for l in open('c1-grey-3d-v81.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V);idx=[i for i,f in enumerate(F) if max(f)>=11205]
grid=defaultdict(list);cell=0.1
for i in idx:
 pts=V[F[i]];lo=np.floor(pts.min(0)/cell).astype(int);hi=np.floor(pts.max(0)/cell).astype(int)
 for x in range(lo[0],hi[0]+1):
  for y in range(lo[1],hi[1]+1):
   for z in range(lo[2],hi[2]+1):grid[(x,y,z)].append(i)
cand=set()
for fs in grid.values():
 for a in range(len(fs)):
  for b in range(a+1,len(fs)):
   i,j=fs[a],fs[b]
   if not set(F[i])&set(F[j]):cand.add((min(i,j),max(i,j)))
def seg(p,q,tri):
 a,b,c=[V[x] for x in tri];e1=b-a;e2=c-a;d=q-p;h=np.cross(d,e2);det=e1@h
 if abs(det)<1e-12:return False
 inv=1/det;s=p-a;u=inv*(s@h);qq=np.cross(s,e1);v=inv*(d@qq);t=inv*(e2@qq)
 return 0<t<1 and u>0 and v>0 and u+v<1
hits=[]
for i,j in cand:
 ok=False
 for tri,other in [(F[i],F[j]),(F[j],F[i])]:
  for k in range(3):
   if seg(V[tri[k]],V[tri[(k+1)%3]],other):ok=True
 if ok:hits.append((i,j))
print('nonmain nonshared candidates',len(cand),'interior hits',len(hits),sorted(hits)[:20])
import csv
from collections import Counter
def zero(i):
 a,b,c=[V[x] for x in F[i]];return np.linalg.norm(np.cross(b-a,c-a))==0
cnt=Counter()
with open('nonmain-nonshared-hits.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['face1','face2','zero','coord_matches'])
 for i,j in sorted(hits):
  z=zero(i) or zero(j);m=len({tuple(V[x]) for x in F[i]}&{tuple(V[x]) for x in F[j]})
  cnt[(z,m)]+=1;w.writerow([i,j,z,m])
print(cnt)
