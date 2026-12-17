from section import *
for k in ['bbodyfix','stock10','stock13','stock14','stock15']:
 g=rd(k);print(k,box(g))
 seen=set()
 for f in g.Faces():
  if f.geomType()!='CYLINDER':continue
  c=BRepAdaptor_Surface(f.wrapped).Cylinder()
  p=np.array(c.Location().Coord());u=np.array(c.Axis().Direction().Coord());b=box(f)
  if abs(u[1])<.99 or abs(p[0])>9 or p[2]>46 or p[2]<22:
   if abs(u[2])<.99 or abs(p[0])>3 or b[5]<45 or k!='bbodyfix': continue
  t=tuple(np.round(np.r_[p[[0,2]] if abs(u[1])>.9 else p[:2],c.Radius()*2,b[2:4] if abs(u[1])>.9 else b[4:6]],4))
  if t[2]<1.65 or t in seen:continue
  seen.add(t);print('Y' if abs(u[1])>.9 else 'Z',' '.join('%g'%x for x in t))
