import csv
from collections import defaultdict,Counter
F=[]
for l in open('c1-grey-3d-v66.obj'):
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
main=[i for i,f in enumerate(F) if max(f)<11205]
vf=defaultdict(list)
for i in main:
 for v in F[i]:vf[v].append(i)
pairs={}
for fs in vf.values():
 for a in range(len(fs)):
  for b in range(a+1,len(fs)):
   p=(min(fs[a],fs[b]),max(fs[a],fs[b]));pairs[p]=len(set(F[p[0]])&set(F[p[1]]))
print(Counter(pairs.values()))
