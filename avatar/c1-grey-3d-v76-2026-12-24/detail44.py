import csv, numpy as np
V=[];F=[]
for l in open('c1-grey-3d-v76.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V)
def seg(p,q,tri):
 a,b,c=[V[x] for x in tri];e1=b-a;e2=c-a;d=q-p;h=np.cross(d,e2);det=e1@h
 if abs(det)<1e-12:return None
 inv=1/det;s=p-a;u=inv*(s@h);qq=np.cross(s,e1);v=inv*(d@qq);t=inv*(e2@qq)
 return t,u,v,1-u-v,p+t*d
rows=list(csv.DictReader(open('nonmain-shared1-hits.csv')))
with open('hits44-detail.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['face1','face2','shared','t','u','v','w','x','y','z'])
 for r in rows:
  i,j,s=int(r['face1']),int(r['face2']),int(r['shared']);res=None
  for tri,other in [(F[i],F[j]),(F[j],F[i])]:
   opp=[x for x in tri if x!=s];res=seg(V[opp[0]],V[opp[1]],other)
   if res and 0<res[0]<1:break
  t,u,v,ww,p=res;w.writerow([i,j,s,t,u,v,ww,*p])
print('detail',len(rows))
