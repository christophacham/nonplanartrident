import cadquery as cq,numpy as np
from OCP.BRepAdaptor import BRepAdaptor_Surface as SF
p=cq.Shape.importBrep('../.working-arms/truss/install/frame.brep')
print(len(p.Solids()))
for i,q in enumerate(p.Solids()):
 box=q.BoundingBox()
 if box.ymin<140 and box.ymax>133 and box.xmax>94 and box.zmax>-3:
  print(i,box.xmin,box.xmax,box.zmax)
  if box.zmax>2:continue
  for f in q.Faces():
   if f.geomType()=='CYLINDER':
    c=SF(f.wrapped).Cylinder();print(c.Axis().Location().Coord(),c.Axis().Direction().Coord(),c.Radius())
