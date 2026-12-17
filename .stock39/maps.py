from workspace import *
import trimesh
from shapely.geometry import LineString, box
from shapely.ops import unary_union
for k in ['sideL','bridge','H35','H34','H4','H44','H26','H56','Nebula']:
 g=head[k]
 print(k,g.bounds.ravel().round(2),flush=True)
 for z in (20,38,50,60,70,76,79,81,83,87,89,90,92,93,94.5,96,98,100,102,104,108,112,116,120,126,130,140):
  a=g.section([0,0,1],[0,0,z])
  if a is None:continue
  poly=unary_union([LineString(p[:,:2])for p in a.discrete])
  print('%3d'%z,' '.join('  --' if q.is_empty else '%4.1f'%q.bounds[0] for q in [poly.intersection(LineString([(0,y),(100,y)]))for y in range(2,75,3)]),flush=True)
