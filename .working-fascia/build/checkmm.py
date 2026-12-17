import numpy as np,trimesh as tr
from pathlib import Path
from shapely import union_all,polygons
from manifold3d import Manifold,Mesh
for i in [2,3,4]:
 t=tr.load(f'directCAD{i}.stl')
 if i==4:v=np.stack([t.vertices[:,0],-t.vertices[:,2]-520,t.vertices[:,1]-380],1)
 elif i==2:v=np.stack([t.vertices[:,1],-t.vertices[:,2]-520,t.vertices[:,0].max()-t.vertices[:,0]],1)
 else:v=np.stack([t.vertices[:,1],t.vertices[:,2]+520,t.vertices[:,0]-t.vertices[:,0].min()],1)
 b=Manifold(Mesh(np.array(v,dtype=np.float32),np.array(t.faces,dtype=np.uint32)))
 print(i,b.status(),b.volume(),flush=True);assert b.volume()>1e5
 for j in range(100):
  cur=b.slice(.1+j*.2).simplify(.001)
  if not j:print('first',cur.area(),len(cur.decompose()),flush=True)
  else:
   for p in cur.decompose():
    if p.area()>.02 and (p^prev).area()<1e-6:print('ISLAND',j,p.area(),p.bounds())
  prev=cur
