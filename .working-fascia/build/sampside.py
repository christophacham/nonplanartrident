import trimesh as tr,numpy as np
import manifold3d as md
import sys
from shapely.geometry import Polygon
for name in sys.argv[1:]:
 m=tr.load(name+'.stl');v=m.vertices;v=np.stack([v[:,1],v[:,2]+520,v[:,0]-v[:,0].min()],1)
 b=md.Manifold(md.Mesh(np.array(v,dtype=np.float32),np.array(m.faces,dtype=np.uint32)))
 for h in [.10,1.1]:
  p=b.slice(h).simplify(.01)
  print(name,h,len(p.decompose()),p.area())
  if h<1:s=p
  else:
   k=p-s.offset(.25)
   for t in k.decompose():
    if t.area()>5 and t.bounds()[0]<195:print(round(t.area(),2),np.round(t.bounds(),2))
