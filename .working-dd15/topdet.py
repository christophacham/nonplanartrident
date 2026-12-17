from d16 import *
g=current(4)
for f in g.Faces():
 a=box(f)
 if -15.4<a[0] and a[1]<-6 and -23<a[2] and a[3]<-12 and 75.1<a[4]:print(f.geomType(),a.round(4))
for i in [19,27,16,17,18]:
 p=current(i)
 print(i,box(p))
 for f in p.Faces():
  if f.geomType()!='CYLINDER':continue
  s=BRepAdaptor_Surface(f.wrapped).Cylinder()
  print(s.Radius(),box(f).round(4),s.Axis().Direction().Coord())
