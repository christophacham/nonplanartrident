import os,cadquery as cq,numpy as np
from pathlib import Path
B=Path(os.environ['BASE'])
def bounds(f):
 b=f.BoundingBox();return tuple(round(k,5) for k in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax))
duct=cq.Shape.importBrep(str(B/'.working-fascia/waves/bezel/liveleft.brep'))
face=max([f for f in duct.Faces() if abs(bounds(f)[0]+358.6)<.0001 and abs(bounds(f)[1]+358.6)<.0001],key=lambda f:f.Area())
waves=sorted(face.innerWires(),key=lambda w:w.Center().z,reverse=True)
for w in waves:print(bounds(w),round(cq.Face.makeFromWires(w).Area(),5))
for e in waves[0].Edges():
 print(e.geomType(), bounds(e),[round(m,5) for m in e.startPoint().toTuple()],[round(m,5)for m in e.endPoint().toTuple()],e.radius() if e.geomType()=='CIRCLE' else '')
 if e.geomType()=='BSPLINE':
  c=e._geomAdaptor().BSpline()
  print('degree', c.Degree(), c.NbPoles(),c.NbKnots(),c.IsRational())
