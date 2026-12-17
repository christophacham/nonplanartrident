import numpy as np,trimesh as tr
from shapely import LineString
for name in ['sideLive2']:
 m=tr.load(name+'.stl')
 for y in [120,132.5,157.5,195,270,340]:
  q=m.section(plane_origin=[0,y,0],plane_normal=[0,1,0])
  for p in q.discrete:
   print(y,' '.join(f'{-x-380:.1f},{z+520:.1f}' for x,z in LineString(p[:,[0,2]]).simplify(.15).coords))
