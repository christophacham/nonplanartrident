from d17 import *
p=cq.Shape.importBrep('un17v6.brep')
for i,f in enumerate(p.Faces()):
 a=box(f)
 if a[4]<25 and a[1]>0 and a[2]<-27 and a[3]>-29.407 and (f.Area()<1 or f.geomType()=='PLANE'):print(i,f.geomType(),a.round(4),round(f.Area(),4))
