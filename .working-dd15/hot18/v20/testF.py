import cadquery as cq
from section import *
for n in ['../flush','dd134','dd136','stock37']:
 g=rd(n)
 if n.startswith('dd'):g=g.moved(cq.Location(cq.Vector(195.00063261,-158.90028064,210.90574685)))
 print(n,box(g).round(4),flush=True)
 for f in g.Faces():
  if f.geomType()!='CYLINDER':continue
  c=BRepAdaptor_Surface(f.wrapped).Cylinder()
  if abs(c.Axis().Direction().Y())<.99 or c.Radius()<1.1:continue
  b=box(f);x,y,z=c.Location().Coord()
  if (abs(x)<3 and c.Radius()>11) or (x>5 and z>65) or (abs(x)>10 and z<25):
   print(np.round([x,z,c.Radius(),*b[2:4]],3))
