from readbay import *
for idx in [2,3]:
 o=get(51).Solids()[idx];print(idx,bb(o))
 s=1 if idx==2 else -1
 for j,f in enumerate(o.Faces()):
  x,X,y,Y,z,Z=bb(f)
  if y<140 and y>123 and Y<141 and z>-538 and Z<-518:
   geo=f.geomType()
   if geo=='CYLINDER':geo+=f' r{f._geomAdaptor().Radius():.3f}'
   print(j,geo,bb(f),round(f.Area(),3))
