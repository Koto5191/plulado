import csv
from fractions import Fraction
V=[];F=[]
for l in open('c1-grey-3d-v118.obj'):
 if l.startswith('v '):V.append(tuple(Fraction(x) for x in l.split()[1:4]))
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
rows=[r for r in csv.DictReader(open('nonmain-nonshared-hits.csv')) if r['zero']=='False' and r['coord_matches']=='1']
with open('detail927.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['face1','face2','coord_matches'])
 for r in rows:
  a={V[j] for j in F[int(r['face1'])]};b={V[j] for j in F[int(r['face2'])]}
  w.writerow([r['face1'],r['face2'],len(a&b)])
print(len(rows))
