from readbay import *
for n in [1,2,6,8,230,237]:
 part=c.Shape.importBrep('fan%d.brep'%n)
 print(n)
 for f in sorted(part.Faces(),key=lambda x:-x.Area()):
  if f.geomType()=='PLANE' and abs(f.normalAt().x)>.999 and f.Area()>10:
   print(round(f.Area(),1),round(f.Center().x,6))
