import csv
from fractions import Fraction
V=[];F=[]
for l in open('c1-grey-3d-v117.obj'):
 if l.startswith('v '):V.append(tuple(Fraction(x) for x in l.split()[1:4]))
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
def zero(i):
 a,b,c=[V[j] for j in F[i]]
 u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)];return u[1]*v[2]-u[2]*v[1]==0 and u[2]*v[0]-u[0]*v[2]==0 and u[0]*v[1]-u[1]*v[0]==0
rows=[r for r in csv.DictReader(open('nonmain-nonshared-hits.csv')) if r['zero']=='True']
with open('detail1007.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['face1','face2','face1_zero','face2_zero'])
 for r in rows:w.writerow([r['face1'],r['face2'],zero(int(r['face1'])),zero(int(r['face2']))])
print(len(rows))
