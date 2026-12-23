import numpy as np
from collections import defaultdict
V=[];F=[]
for l in open('c1-grey-3d-v70.obj'):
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
def clip(poly,a,b):
 out=[]
 for i in range(len(poly)):
  cur,prv=poly[i],poly[i-1]
  dc=np.cross(b-a,cur-a);dp=np.cross(b-a,prv-a)
  if dc>=0:
   if dp<0:out.append(prv+(cur-prv)*(dp/(dp-dc)))
   out.append(cur)
  elif dp>=0:out.append(prv+(cur-prv)*(dp/(dp-dc)))
 return out
def area(poly):
 return abs(sum(np.cross(poly[i],poly[(i+1)%len(poly)]) for i in range(len(poly))))/2 if len(poly)>2 else 0
cop=[];over=[]
for (i,j),sh in pairs.items():
 if len(sh)!=1:continue
 s=list(sh)[0];a,b,c=[V[x] for x in F[i]];n=np.cross(b-a,c-a);ln=np.linalg.norm(n)
 if ln==0:continue
 dists=[abs((V[x]-a)@(n/ln)) for x in F[j]]
 if max(dists)<1e-9:
  cop.append((i,j,s))
  # project to dominant plane
  k=np.argmax(abs(n));axes=[x for x in range(3) if x!=k]
  p1=[V[x][axes] for x in F[i]];p2=[V[x][axes] for x in F[j]]
  if np.cross(p1[1]-p1[0],p1[2]-p1[0])<0:p1=p1[::-1]
  poly=p2
  for t in range(3):poly=clip(poly,p1[t],p1[(t+1)%3])
  ar=area(poly)
  if ar>1e-12:over.append((i,j,s,ar))
print('coplanar',len(cop),'overlap',len(over))
for o in over[:20]:print(o)
