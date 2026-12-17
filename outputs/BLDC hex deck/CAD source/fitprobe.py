import cadquery as cq
from pod import *
p=cq.Shape.importBrep('new0.brep')
for x in xs:
 for y in ys:
  assert not p.intersect(cq.Solid.makeCylinder(2.199,5.4,(x,y,31.701))).Solids()
  assert not p.intersect(cq.Solid.makeCylinder(1.749,9.5,(x,y,27.901))).Solids()
  ring=cq.Solid.makeCylinder(3.91,5,(x,y,31.899)).cut(cq.Solid.makeCylinder(2.6,5,(x,y,31.899)))
  assert not ring.cut(p).Solids()
  print(x,y,'pilot, screw clearance and seating annulus verified')
