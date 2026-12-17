from d16 import *
import shapely as sp
from math import degrees
v=cq.Shape.importBrep('curve16.brep')
for s in [-1,1]:
 for y in [-17.18,-18.5,-20.685]:
  pp=v.intersect(cq.Face.makePlane(120,120,(0,y,0),(0,1,0)))
  face=[f for f in pp.Faces() if box(f)[0]<s*16.135<box(f)[1] and box(f)[4]<17][0]
  w=face.outerWire()
  line=sp.LineString([p.toTuple()[::2] for p in w.sample(.003)[0]])
  p=sp.Point(s*16.135,19.445);print(s,y,face.Area(),p.distance(line))
  if y==-18.5: print(' '.join('%.2f/%.2f'%(x,h) for x,h in line.simplify(.04).coords if h<24))
