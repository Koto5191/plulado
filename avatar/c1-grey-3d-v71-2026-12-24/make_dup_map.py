import collections,csv
verts=[];faces=[]
for line in open('c1-grey-3d-v71.obj'):
 if line.startswith('v '): verts.append(tuple(map(float,line.split()[1:4])))
 elif line.startswith('f '): faces.append(tuple(int(x.split('/')[0])-1 for x in line.split()[1:4]))
d=collections.defaultdict(list)
for i,v in enumerate(verts): d[v].append(i)
dups=[(k,v) for k,v in d.items() if len(v)>1]
zero=[i for i,f in enumerate(faces) if len({verts[j] for j in f})<3]
with open('dup-map.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['x','y','z','vertex_count','vertices','zero_faces'])
 for k,v in dups:
  zf=[i for i in zero if any(j in set(v) for j in faces[i])]
  w.writerow([*k,len(v),' '.join(map(str,v)),' '.join(map(str,zf))])
print('groups',len(dups),'zero',len(zero))
