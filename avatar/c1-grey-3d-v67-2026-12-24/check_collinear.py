import numpy as np,itertools
from collections import defaultdict
V=[];F=[]
for l in open('c1-grey-3d-v67.obj'):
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
cand=over=end=0
for (i,j),sh in pairs.items():
 if len(sh)!=1:continue
 s=list(sh)[0];a,b,c=[V[x] for x in F[i]];n=np.cross(b-a,c-a);ln=np.linalg.norm(n)
 if ln==0 or max(abs((V[x]-a)@(n/ln)) for x in F[j])>=1e-9:continue
 k=np.argmax(abs(n));ax=[x for x in range(3) if x!=k]
 for e1,e2 in itertools.product([(F[i][t],F[i][(t+1)%3]) for t in range(3)],[(F[j][t],F[j][(t+1)%3]) for t in range(3)]):
  p1,p2=V[e1[0]][ax],V[e1[1]][ax];p3,p4=V[e2[0]][ax],V[e2[1]][ax];d=p2-p1
  if abs(np.cross(d,p4-p3))<1e-12 and abs(np.cross(d,p3-p1))<1e-9:
   cand+=1;L=np.linalg.norm(d)
   if L==0:continue
   u=d/L;t3=(p3-p1)@u;t4=(p4-p1)@u;lo=max(0,min(t3,t4));hi=min(L,max(t3,t4))
   # exclude shared point only overlap at s
   if hi-lo>1e-9:over+=1
   elif hi>=lo-1e-9 and np.linalg.norm(p1+lo*u-V[s][ax])>1e-9:end+=1
print('collinear cand',cand,'overlap',over,'endpoint',end)
