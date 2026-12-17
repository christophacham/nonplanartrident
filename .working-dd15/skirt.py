from d16 import *
from shapely.geometry import Polygon,Point
import shapely as sp
p=cq.Shape.importBrep('curve16.brep')
for tag,part in [('Original',ref(37)),('current',p)]:
 print(tag,flush=True)
 for y0 in [-29.4,-29.30,-29.01,-28.8,-28.45,-27.50]:
  sect=part.intersect(cq.Face.makePlane(120,120,(0,y0,0),(0,1,0)))
  def line(w):return [v.toTuple()[::2] for v in w.sample(.0008)[0]]
  for f in sect.Faces():
   if f.Area()<155:continue
   P=Polygon(line(f.outerWire()),[line(w) for w in f.innerWires()]); outer=P.exterior
   for q in P.interiors:
    pp=Polygon(q); x,z=pp.centroid.coords[0]
    if 18<z<21 and abs(x)<20 and abs(x)>13:
     close=sp.shortest_line(q,outer)
     print('y %.2f c %.3f %.3f width %.4f outer %.4f,%.4f inner %.4f,%.4f'%(y0,x,z,q.distance(outer),*close.coords[1],*close.coords[0]))
