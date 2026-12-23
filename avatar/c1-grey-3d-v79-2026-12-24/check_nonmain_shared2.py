import numpy as np
from collections import defaultdict
V=[];F=[]
for l in open('c1-grey-3d-v79.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V);idx=[i for i,f in enumerate(F) if max(f)>=11205]
vf=defaultdict(list)
for i in idx:
 for v in F[i]:vf[v].append(i)
pairs={}
for fs in vf.values():
 for a in range(len(fs)):
  for b in range(a+1,len(fs)):
   p=(min(fs[a],fs[b]),max(fs[a],fs[b]));pairs[p]=set(F[p[0]])&set(F[p[1]])
cop=same=zero=0
for (i,j),sh in pairs.items():
 if len(sh)!=2:continue
 a,b=list(sh);c=[x for x in F[i] if x not in sh][0];d=[x for x in F[j] if x not in sh][0]
 n=np.cross(V[b]-V[a],V[c]-V[a]);ln=np.linalg.norm(n);n2=np.cross(V[b]-V[a],V[d]-V[a])
 if ln==0 or np.linalg.norm(n2)==0:
  zero+=1;continue
 dist=abs((V[d]-V[a])@(n/ln))
 if dist<1e-9:
  cop+=1
  # same side of AB line in plane
  if np.dot(np.cross(V[b]-V[a],V[c]-V[a]),np.cross(V[b]-V[a],V[d]-V[a]))>0:same+=1
print('nonmain shared2 normal coplanar',cop,'same-side',same,'zero-involved',zero)
