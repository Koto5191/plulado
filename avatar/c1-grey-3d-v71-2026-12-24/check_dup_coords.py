import collections
verts=[]
for line in open('c1-grey-3d-v71.obj'):
 if line.startswith('v '): verts.append(tuple(map(float,line.split()[1:4])))
d=collections.defaultdict(list)
for i,v in enumerate(verts): d[v].append(i)
dups={k:v for k,v in d.items() if len(v)>1}
print('dup coords',len(dups),'verts involved',sum(len(v) for v in dups.values()),dict(collections.Counter(len(v) for v in dups.values())))
for k,v in dups.items(): print(k,len(v),v[0],v[-1])
print('pole-like pattern, intent unconfirmed')
