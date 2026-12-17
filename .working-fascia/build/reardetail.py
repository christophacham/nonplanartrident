from revprobe import *
for name in ['revLfoot','revRfoot','chassis491','chassis501','oldRear']:
 o=c.Shape.importBrep(name+'.brep')
 print(name)
 for j,f in enumerate(o.Faces()):
  if f.geomType()!='CYLINDER':continue
  cyl=f._geomAdaptor();r=cyl.Radius()
  if abs(cyl.Axis().Direction().Z())<.99:continue
  d=bb(f)
  if not (r>=1.24 and d[-1]-d[-2]>2) or (name=='oldRear' and r<1.5):continue
  p=cyl.Axis().Location()
  if name=='oldRear' and (d[0]>-312 and d[1]<-70):continue
  if f.Area()>12: print(j,round(r,3),round(p.X(),3),round(p.Y(),3),d[-2:])
