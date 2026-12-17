from hardwarecheck import *
from shapely.geometry import LineString,Point
import shapely as sh
for i,centers in [(1,rear+middle),(2,front)]:
 m=tr.load('baseline%d.stl'%(i+1))
 for z in [-507.999,-507,-505,-504.001]:
  s=m.section([0,0,1],[0,0,z])
  lines=[LineString(p[:,:2]) for p in s.discrete]
  print(i+1,z)
  for x,y in centers:
   a=Point(x,y)
   d=sorted([(round(u.distance(a),4),np.round(u.bounds,2)) for u in lines],key=lambda p:p[0])
   print(x,y,d[0][0],d[1][0],d[1][1])
