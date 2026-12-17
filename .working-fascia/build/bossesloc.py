from revprobe import *
o=get(51).Solids()[2]
for j,f in enumerate(o.Faces()):
 if f.geomType()=='CYLINDER':
  v=f._geomAdaptor()
  if abs(v.Axis().Direction().Z())>.99 and v.Radius()>1:
   a,A,b,B,z,Z=bb(f)
   if B-b>=2:print(j,v.Radius(),bb(f))
