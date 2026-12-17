from inspection import *
import trimesh as tm
from OCP.BRepAdaptor import BRepAdaptor_Surface as bs
for i in (3,18):
 s=cq.Shape.importBrep('sherpadirect%d.brep'%i)
 v,f=s.tessellate(.002,.09)
 m=tm.Trimesh([x.toTuple()for x in v],f)
 offset=[0,0] if i==3 else [8.6,0]
 print(i,'bbox',bounds(s))
 for z in np.arange(3.10,17.0,.4):
  q=tm.intersections.mesh_plane(m,[0,0,1],[0,0,z]).reshape(-1,3)
  r=np.linalg.norm(q[:,:2]-offset,axis=1)
  print(round(z,2),round(r.min(),3),round(r.max(),3))
