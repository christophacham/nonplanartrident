from d16 import *
from shapely.geometry import Polygon,Point
import shapely as sp
for name,part in [('v16',cq.Shape.importBrep('curve16.brep')),('v14',cover()),('v4',ref(37))]:
 for depth in [.003,.1,.20,.29,.32,.34,.36,.38,.4,.6,.8,1.2,1.6,2.5] if name=='v16' else [.01,.4,.8]:
  y0=-29.40277+depth; sect=part.intersect(cq.Face.makePlane(120,120,(0,y0,0),(0,1,0)))
  def line(w):return [v.toTuple()[::2] for v in w.sample(.0005)[0]]
  for f in sect.Faces():
   if f.Area()<155:continue
   P=Polygon(line(f.outerWire()),[line(w) for w in f.innerWires()]); outer=P.exterior
   holes=[]
   for q in P.interiors:
    pp=Polygon(q); x,z=pp.centroid.coords[0]
    if 18<z<21 and abs(x)<20 and abs(x)>13:holes.append((round(x,2), round(q.distance(outer),3)))
   print(name,depth,'closed',holes,'rim to axis R/L',*[round(outer.distance(Point(x,19.445)),3) for x in [16.25,-16.31]],flush=True)
