import numpy as np
from collections import defaultdict
V=[];F=[]
for l in open('c1-grey-3d-v58.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V);main=[i for i,f in enumerate(F) if max(f)<11205]
vf=defaultdict(list)
for i in main:
 for v in F[i]:vf[v].append(i)
pairs={}
for fs in vf.values():
 for a in range(len(fs)):
  for b in range(a+1,len(fs)):
   p=(min(fs[a],fs[b]),max(fs[a],fs[b]));pairs[p]=set(F[p[0]])&set(F[p[1]])
cop=[]
for (i,j),sh in pairs.items():
 if len(sh)!=2:continue
 A,B=list(sh);C=[x for x in F[i] if x not in sh][0];D=[x for x in F[j] if x not in sh][0]
 n=np.cross(V[B]-V[A],V[C]-V[A]);ln=np.linalg.norm(n)
 if ln==0:continue
 dist=abs((V[D]-V[A])@(n/ln))
 if dist<1e-9:
  # same side in plane: cross AB x AC vs AB x AD dot
  same=np.cross(V[B]-V[A],V[C]-V[A])@np.cross(V[B]-V[A],V[D]-V[A])>0
  cop.append((i,j,A,B,C,D,same,dist))
print('coplanar',len(cop),'same',sum(c[6] for c in cop))
for c in cop[:20]:print(c)
