from repos import *
from section import *
for k in sys.argv[1:]:
 a=rd(k)
 bb=box(a);print(k,bb.round(3));q=set()
 for f in a.Faces():
  if f.geomType()!='CYLINDER':continue
  c=BRepAdaptor_Surface(f.wrapped).Cylinder()
  if abs(c.Axis().Direction().Z())<.98:continue
  b=box(f);p=c.Location().Coord()
  if b[5]-b[4]<.6 or b[5]<(bb[5]-22):continue
  t=tuple([round(float(x),3) for x in [*p[:2],2*c.Radius(),*b[4:]]])
  if t in q:continue
  q.add(t);print(*t)
