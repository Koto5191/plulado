import numpy as np,itertools
from collections import defaultdict
V=[];F=[]
for l in open('c1-grey-3d-v61.obj'):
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
def segint(p1,p2,p3,p4):
 d1=p2-p1;d2=p4-p3;den=np.cross(d1,d2)
 if abs(den)<1e-12:return None
 t=np.cross(p3-p1,d2)/den;u=np.cross(p3-p1,d1)/den
 if 0<=t<=1 and 0<=u<=1:return p1+t*d1
hits=[]
for (i,j),sh in pairs.items():
 if len(sh)!=1:continue
 s=list(sh)[0];a,b,c=[V[x] for x in F[i]];n=np.cross(b-a,c-a);ln=np.linalg.norm(n)
 if ln==0 or max(abs((V[x]-a)@(n/ln)) for x in F[j])>=1e-9:continue
 k=np.argmax(abs(n));ax=[x for x in range(3) if x!=k]
 e1=[(F[i][t],F[i][(t+1)%3]) for t in range(3)];e2=[(F[j][t],F[j][(t+1)%3]) for t in range(3)]
 for x,y in itertools.product(e1,e2):
  r=segint(V[x[0]][ax],V[x[1]][ax],V[y[0]][ax],V[y[1]][ax])
  if r is not None and np.linalg.norm(r-V[s][ax])>1e-9:
   hits.append((i,j,s,x,y,r.tolist()));break
print('boundary hits',len(hits))
for h in hits[:20]:print(h)
