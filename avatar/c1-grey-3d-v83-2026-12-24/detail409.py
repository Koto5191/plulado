import csv,numpy as np
V=[];F=[]
for l in open('c1-grey-3d-v83.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V)
def seg(p,q,tri):
 a,b,c=[V[x] for x in tri];e1=b-a;e2=c-a;d=q-p;h=np.cross(d,e2);det=e1@h
 if abs(det)<1e-12:return None
 inv=1/det;s=p-a;u=inv*(s@h);qq=np.cross(s,e1);v=inv*(d@qq);t=inv*(e2@qq)
 return t,u,v,p+t*d
rows=list(csv.DictReader(open('hits409.csv')));out=[]
for r in rows:
 i,j=int(r['face1']),int(r['face2']);found=None
 for tri,other,dir_ in [(F[i],F[j],'i'),(F[j],F[i],'j')]:
  for k in range(3):
   res=seg(V[tri[k]],V[tri[(k+1)%3]],other)
   if res and 0<res[0]<1 and res[1]>0 and res[2]>0 and res[1]+res[2]<1:found=(dir_,k,*res);break
  if found:break
 out.append([i,j,found[0],found[1],found[2],found[3],found[4],*found[5]])
with open('hits409-detail.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['face1','face2','dir','edge','t','u','v','x','y','z']);w.writerows(out)
print('detail409',len(out))
