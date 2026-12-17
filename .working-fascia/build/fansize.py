from readbay import *
for idx in [0,1,8,230,237]:
 m=c.Shape.importBrep('fan%d.brep'%idx)
 for f in m.Faces():
  if f.geomType()=='PLANE' and abs(f.normalAt().x)>.99 and (f.Area()>500 or idx>200):print(idx,round(f.Area(),3),bb(f))
