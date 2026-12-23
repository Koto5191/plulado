import numpy as np,csv
V=[];F=[]
for l in open('c1-grey-3d-v68.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V);hits=[(503,973,475),(499,975,582),(3970,3977,2096),(3977,3980,2103),(3977,3982,2103),(3976,3980,2102),(16173,16215,8288),(16196,16217,8289)]
def seg(p,q,tri):
 a,b,c=[V[x] for x in tri];e1=b-a;e2=c-a;d=q-p;h=np.cross(d,e2);det=e1@h
 if abs(det)<1e-12:return None
 inv=1/det;s=p-a;u=inv*(s@h);qq=np.cross(s,e1);v=inv*(d@qq);t=inv*(e2@qq)
 if 0<=u<=1 and 0<=v and u+v<=1 and 0<t<1:return t,u,v,1-u-v,p+t*d
for i,j,s in hits:
 for tri,other in [(F[i],F[j]),(F[j],F[i])]:
  opp=[x for x in tri if x!=s];r=seg(V[opp[0]],V[opp[1]],other)
  if r:print(i,j,s,opp,[round(float(x),6) for x in r[:4]],[round(float(x),6) for x in r[4]])
