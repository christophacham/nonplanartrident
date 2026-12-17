from d17 import *
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from sys import argv
def unify(a):
 u=ShapeUpgrade_UnifySameDomain(a.wrapped,True,True,True)
 u.SetLinearTolerance(.000015);u.SetAngularTolerance(.000002);u.Build()
 b=cq.Shape.cast(u.Shape())
 return b
if __name__=='__main__':
 for j in argv[1:]:
  v=cq.Shape.importBrep('b17v'+j+'.brep')
  g=unify(v)
  print('unify',len(g.Solids()),g.isValid(),len(v.Faces()),len(g.Faces()),g.Volume())
  for f in g.Faces():
   a=box(f)
   if f.Area()>100 and a[2]<-29.4:print(f.geomType(),a.round(3),f.Area())
  if g.isValid():
   g.exportBrep('un17v'+j+'.brep')
   g.exportStl('un17v'+j+'.stl',tolerance=.0025,angularTolerance=.083,relative=False)
