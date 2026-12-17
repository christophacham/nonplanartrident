exec(open('exact.py').read().split('with open')[0])
from OCP.BRep import BRep_Tool
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
a=solids[0]
print('tolerance',max(BRep_Tool.Tolerance_s(f.wrapped)for f in a.Faces()),max(BRep_Tool.Tolerance_s(e.wrapped)for e in a.Edges()))
print('solid',a.Volume(),a.ShapeType(),len(a.Faces()),len(a.Edges()))
for t,gap in [(0,.4),(20,.2),(20,.4)]:
 slab=cq.Workplane('XY').box(80,80,5).val().translate((0,0,-2.5)).rotate((0,0,0),(0,1,0),t).translate((0,0,z0-gap))
 e=BRepExtrema_DistShapeShape(a.wrapped,slab.wrapped)
 print(t,gap,e.Value(),e.NbSolution(),e.PointOnShape1(1).Coord(),e.PointOnShape2(1).Coord(),slab.isValid())
 for i,face in enumerate(a.Faces()):
  if face.BoundingBox().zmin < -.57 and face.Center().z < -.1:
   print(i,face.geomType(),face.distance(slab),face.Center().toTuple())
