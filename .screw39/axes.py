from workspace import *
from math import radians
from shapely.geometry import Polygon
from shapely.ops import unary_union
for angle in (0,1.75,2.5,3.,3.25):
 for cx in (33.56,33.68,33.77):
  best=[]
  for ty in [30.15,30.20,30.25]:
   cy=ty-3.5+(98.6-85)*np.tan(np.radians(angle))
   a=np.radians(angle)
   pt=(cx,cy+2.4*np.tan(a),82.6)
   g=cyl(pt,(0,-sin(a),cos(a)),1.5,20)
   m=mesh(g,.005)
   d,k=client.min_distance_single(m,return_name=True)
   best.append([round(cy,3),round(d,3),k])
  print(angle,cx,best,flush=True)
