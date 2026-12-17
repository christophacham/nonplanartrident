from section import *
for k in ['heatcore/H13','heatcore/H18','heatcore/H5','dd20','dd23','dd24','dd28','dd31','dd33']:
 a=rd(k); bb=box(a)
 if k.startswith('dd'):o=np.array([-195.00063261,158.90028064,-210.90574685])
 else:o=np.array([95.98594,8,-25.4])
 print(k,bb[4]-o[2],bb[5]-o[2],flush=True);u=set()
 for f in a.Faces():
  if f.geomType()!='CYLINDER':continue
  c=BRepAdaptor_Surface(f.wrapped).Cylinder();d=c.Axis().Direction()
  if abs(d.Z())<.999:continue
  p=np.array(c.Location().Coord())-o
  if np.linalg.norm(p[:2])>12:continue
  z=box(f)[4:]-o[2]
  if z[1]-z[0]<.6: continue
  t=tuple(round(float(q),3) for q in [*p[:2],2*c.Radius(),*z])
  if t not in u:u.add(t);print(t)
