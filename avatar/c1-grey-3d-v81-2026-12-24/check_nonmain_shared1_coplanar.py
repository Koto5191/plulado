import numpy as np
from collections import defaultdict
V=[];F=[]
for l in open('c1-grey-3d-v81.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V);idx=[i for i,f in enumerate(F) if max(f)>=11205]
def zero(i):
 a,b,c=[V[x] for x in F[i]];return np.linalg.norm(np.cross(b-a,c-a))==0
vf=defaultdict(list)
for i in idx:
 for v in F[i]:vf[v].append(i)
pairs={}
for fs in vf.values():
 for a in range(len(fs)):
  for b in range(a+1,len(fs)):
   p=(min(fs[a],fs[b]),max(fs[a],fs[b]));pairs[p]=set(F[p[0]])&set(F[p[1]])
cop=z=0
for (i,j),sh in pairs.items():
 if len(sh)!=1:continue
 if zero(i) or zero(j):z+=1;continue
 a,b,c=[V[x] for x in F[i]];n=np.cross(b-a,c-a);n/=np.linalg.norm(n)
 if max(abs((V[x]-a)@n) for x in F[j])<1e-9:cop+=1
print('nonmain shared1 normal coplanar',cop,'zero-involved',z)
