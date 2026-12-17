from workspace import *
from scipy.spatial import cKDTree
for k in ['H50','sideL','bridge','H35','H34','H4','Nebula','H44']:
 print(k)
 for z in ([83,85.5,87] if k=='H50' else [76,83,86,89,92,97,99,105,115,126,132,137]):
  direct=head[k].section([0,0,1],[0,0,z])
  if direct is None:continue
  from shapely.geometry import LineString,box
  from shapely.ops import unary_union
  lines=unary_union([LineString(p[:,:2])for p in direct.discrete]).intersection(box(0,-20,45,55))
  if lines.is_empty:continue
  print(z,np.round(lines.bounds,2), 'front@27 Y', np.round(lines.intersection(box(0,25.9,50,29)).bounds,2))
  if k=='H50' and z==85.5:print([np.round(o.coords,1).tolist()for o in lines.simplify(.1).geoms if o.length>3] if hasattr(lines,'geoms') else lines.simplify(.1).wkt[:600])
