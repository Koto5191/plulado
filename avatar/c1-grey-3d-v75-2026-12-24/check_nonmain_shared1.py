import numpy as np
from collections import defaultdict
V=[];F=[]
for l in open('c1-grey-3d-v75.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V);main=[i for i,f in enumerate(F) if max(f)>=11205]
vf=defaultdict(list)
for i in main:
 for v in F[i]:vf[v].append(i)
pairs={}
for fs in vf.values():
 for a in range(len(fs)):
  for b in range(a+1,len(fs)):
   p=(min(fs[a],fs[b]),max(fs[a],fs[b]));pairs[p]=set(F[p[0]])&set(F[p[1]])
def seg(p,q,tri):
 a,b,c=[V[x] for x in tri];e1=b-a;e2=c-a;d=q-p
 h=np.cross(d,e2);det=e1@h
 if abs(det)<1e-12:return False
 inv=1/det;s=p-a;u=inv*(s@h)
 if u<0 or u>1:return False
 qq=np.cross(s,e1);v=inv*(d@qq)
 if v<0 or u+v>1:return False
 t=inv*(e2@qq);return 0<t<1
hits=[]
for (i,j),sh in pairs.items():
 if len(sh)!=1:continue
 s=list(sh)[0];hit=False
 for tri,other in [(F[i],F[j]),(F[j],F[i])]:
  opp=[x for x in tri if x!=s]
  if seg(V[opp[0]],V[opp[1]],other):hit=True
 if hit:hits.append((i,j,s))
print('hits',len(hits))
with open('nonmain-shared1-hits.csv','w') as out:
 out.write('face1,face2,shared\n')
 for a,b,s in hits: out.write(f'{a},{b},{s}\n')
