import numpy as np,trimesh as tr,sys
from shapely import LineString
m=tr.load(sys.argv[1]+'.stl')
for z in [-521,-524,-526,-530,-538,-547,-562,-574,-580,-583]:
 q=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
 print('z',z)
 for p in q.discrete:
  if p[:,0].max()<-1:continue
  u=[(x,y) for x,y in LineString(p[:,:2]).simplify(.45).coords if x>0 and x<160]
  if u: print(' '.join(f'{x:.1f},{y:.1f}' for x,y in u))
