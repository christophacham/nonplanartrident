from inspectbase import *
for n in [2,3]:
 o=c.Shape.importBrep(str(n)+'.brep')
 print(n)
 for i,f in enumerate(o.Faces()):
  a,A,y,Y,z,Z=bb(f)
  if y<41 and abs(a)>180 and (f.geomType()=='CYLINDER' or abs(a-A)<.01 or abs(z-Z)<.01) and f.Area()>18:print(i,f.geomType(),round(f.Area()),*bb(f))
