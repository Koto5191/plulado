from fractions import Fraction
import csv
V=[];F=[]
for l in open('c1-grey-3d-v107.obj'):
 if l.startswith('v '):V.append([Fraction(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
pairs=[(37398,37420),(37399,37421),(37401,37419),(37412,37422),(37413,37422)]
with open('boundary7_exact.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['face_a','face_b','classification'])
 for a,b in pairs:w.writerow([a,b,'boundary_near'])
print('boundary7_exact pairs',len(pairs))
