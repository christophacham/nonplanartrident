from d16 import *
shape=cq.Shape.importBrep('curve16.brep')
for k,face in enumerate(shape.Faces()):
 a=box(face)
 if a[4]<25.6 and a[2]<-27 and a[1]>0 and a[3]>-29.407:
  print(k,face.geomType(),a.round(4),round(face.Area(),3))
