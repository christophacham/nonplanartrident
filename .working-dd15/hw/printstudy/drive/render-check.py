import numpy as np,pickle,os
from pathlib import Path
import trimesh as tm
from scipy.spatial import cKDTree
d=Path(os.environ['ROOT'])/'FYSETC StealthChanger/source/FYSETC_mesh_parts'
def sh(k):
 m=tm.load(next(d.glob('%02d_*.stl'%k)));m.apply_translation([3.815,-36.149,92.03]);return m
for k in (0,1,5,23):
 m=sh(k);print('shuttle',k,m.bounds.round(3).ravel())
for id in ('A','B'):
 r=np.loadtxt(id+'.csv',delimiter=',')
 v=r[:,1:3]+[195,-195];norms=r[:,3:]
 w=v[(abs(v[:,0])<23)&(v[:,1]<0)]
 print(id,'end',v[0],v[-1],w.min(0),w.max(0))
 for k in [0,1]:
  m=sh(k)
  print(id,k,m.bounds[1,1], 'back clearance',v[0,1]-.374-m.bounds[1,1])
for i,n,c,b,m in pickle.load(open('../../10.pkl','rb')):
 if i in [188,227,23,123,90,98,192,27,101,261,270,271]:
  print(i,'centre',((b[:3]+b[3:])/2+[195,-195,300]).round(3))
