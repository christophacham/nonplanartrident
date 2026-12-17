from inspectcad import *
a=c.Shape.importBrep('../flush/crop.brep')
for f in a.Faces():
 if f.geomType()=='PLANE' and f.Area()>64 and f.BoundingBox().ymax>9.9 and f.BoundingBox().ymin<4 and f.BoundingBox().zmin>-578 and f.BoundingBox().zmax<-528: print(*bb(f))
