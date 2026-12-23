import collections, itertools
verts=[];faces=[]
for line in open('c1-grey-3d-v70.obj'):
 if line.startswith('v '): verts.append(tuple(map(float,line.split()[1:4])))
 elif line.startswith('f '): faces.append(tuple(int(x.split('/')[0])-1 for x in line.split()[1:4]))
def counts(idxs):
 d=collections.defaultdict(list)
 for i in idxs:
  for v in faces[i]: d[v].append(i)
 pairs={}
 for v,fs in d.items():
  for a,b in itertools.combinations(sorted(fs),2): pairs[(a,b)]=pairs.get((a,b),0)+1
 return collections.Counter(pairs.values())
main=[i for i,f in enumerate(faces) if max(f)<11205]
non=[i for i in range(len(faces)) if i not in set(main)]
print('verts',len(verts),'faces',len(faces))
print('main',len(main),dict(counts(main)))
print('nonmain',len(non),dict(counts(non)))
print('all',dict(counts(range(len(faces)))))
