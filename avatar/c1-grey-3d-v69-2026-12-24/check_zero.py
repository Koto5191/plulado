import numpy as np
V=[];F=[]
for l in open('c1-grey-3d-v69.obj'):
 if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
 if l.startswith('f '):F.append([int(x)-1 for x in l.split()[1:4]])
V=np.array(V);z=[]
for i,f in enumerate(F):
 a,b,c=V[f];area=np.linalg.norm(np.cross(b-a,c-a))/2
 if area==0:z.append(i)
print(len(z),z[:10])
print('main',sum(1 for i in z if max(F[i])<11205),'outside',sum(1 for i in z if max(F[i])>=11205))
