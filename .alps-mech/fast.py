from cartridge import *
from check import *
from itertools import combinations
p=pickle.load(open('groups.pkl','rb'))
for k,v in p.items():
 for i,(n,c,m) in enumerate(v):
  if k=='Loom':
   for l,z in p.items():
    for j,(n2,c2,b) in enumerate(z):
     if (k==l and j<=i) or np.any(np.minimum(b.bounds[1],m.bounds[1])-np.maximum(b.bounds[0],m.bounds[0])<0): continue
     manager=cm([(n,c,m)]); r,d=manager.in_collision_single(b,return_data=True)
     if r:
      xyz=np.array([v.point for v in d]);print(n,n2,'hits',len(d),xyz.min(0).round(2),xyz.max(0).round(2),flush=True)
