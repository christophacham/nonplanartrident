import cadquery as cq,numpy as np
from collections import Counter
from OCP.BRepAdaptor import BRepAdaptor_Surface
for item in ['../../.working-dd15/hot18/stock55.brep','../../.working-cpap/31_55.brep']:
 g=cq.Shape.importBrep(item)
 print(item,len(g.Faces()),Counter(f.geomType()for f in g.Faces()))
 for f in sorted(g.Faces(),key=lambda a:-a.Area())[:25]:
  b=f.BoundingBox()
  print(round(f.Area(),1),f.geomType(),np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],2),round(BRepAdaptor_Surface(f.wrapped).Cylinder().Radius(),2) if f.geomType()=='CYLINDER'else '-')
 print('submillimetre faces')
 print([(round(f.Area(),6),f.geomType(),np.round(f.Center().toTuple(),3).tolist())for f in sorted(g.Faces(),key=lambda a:a.Area())[:6]])
