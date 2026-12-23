from fractions import Fraction
import csv
V=[];F=[]
for l in open('c1-grey-3d-v113.obj'):
 if l.startswith('v '):V.append([Fraction(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
def sub(a,b):return [a[i]-b[i] for i in range(3)]
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def dot(a,b):return sum(a[i]*b[i] for i in range(3))
def seg(p0,p1,tri):
 A,B,C=[V[i] for i in tri];e1=sub(B,A);e2=sub(C,A);d=sub(p1,p0);h=cross(d,e2);det=dot(e1,h)
 if det==0:return None
 s=sub(p0,A);u=dot(s,h)/det;q=cross(s,e1);v=dot(d,q)/det;t=dot(e2,q)/det;w=1-u-v
 return t,u,v,w
rows=list(csv.reader(open('boundary7.csv')))
out=[]
for r in rows:
 i=int(r[0]);j=int(r[1]);e=int(r[3])
 a,b=(i,j) if r[2]=='i' else (j,i)
 tri=F[b];p0=V[F[a][e]];p1=V[F[a][(e+1)%3]]
 res=seg(p0,p1,tri)
 assert 0<res[0]<1 and all(x>=0 for x in res[1:]) and sum(x==0 for x in res[1:])==1
 out.append([i,j,e]+[str(x) for x in res]+['boundary_contact' if 0 in res[1:] else 'interior'])
with open('boundary7_exact.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['face_i','face_j','edge','t','u','v','w','classification']);w.writerows(out)
print('boundary7_exact records',len(out),'interior',sum(x[-1]=='interior' for x in out))
