from workspace import *
from shapely.geometry import LineString,box
from shapely.ops import unary_union
for n in ('sideL','bridge'):
 g=head[n];v=g.vertices
 print(n,v[v[:,0].argmin()])
 for z in [88.8,95,99,100.5,100.9,101.005,101.6,102,102.6,103,104]:
  d=g.section([0,0,1],[0,0,z])
  if not d:continue
  x=min(p[:,0].min() for p in d.discrete)
  a=unary_union([LineString(p[:,:2]) for p in d.discrete])
  print(z,round(x,5),np.round(a.intersection(box(0,0,x+.015,50)).bounds,4))
print('fixed/station camera')
