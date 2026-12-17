import trimesh as tm
import numpy as np,csv
from pick import pick
from review import pipe
from numpy.linalg import norm
from scipy.spatial import cKDTree
from pathlib import Path
d=list(csv.reader(open('snap/data.csv')));t=np.array(d[1:],float)
st=tm.load(next(Path('snap').glob('*.stl'))).apply_translation([0,0,-2.8])
print('clip',st.is_volume,st.volume,st.extents)
a=np.load('snap/corr.npz');p,h,c=[a[u]for u in 'phc']
cmodel=tm.collision.CollisionManager();cmodel.add_object('clip',st)
for i,row in enumerate(t):
 k=i-1
 rr=pick(k)[-1]
 if row[16]>.20:continue
 values=[]
 for j,(r,z,b)in enumerate(zip(rr['ring'],rr['tang'],rr['cp'])):
  y=b-r;y-=z*(y@z);y/=norm(y)
  x=np.cross(y,z);rot=np.stack([x,y,z]).T
  gaps=[]
  for v,dia in zip([p[i],h[i],c[i]],[4.,19.,6.]):
   rel=(v-r)@rot
   mx=rel[(abs(rel[:,2])<10)&(norm(rel,axis=1)<42)]
   gg=cmodel.min_distance_single(pipe(mx,dia/2,60))
   gaps.append(gg)
  values.append(gaps)
 print(k,np.round(values,3).tolist(),flush=True)
