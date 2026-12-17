import os,cadquery as cq,numpy as np
from pathlib import Path
R=Path(os.environ['R'])
bed=cq.importers.importStep(str(R/'20 R2 magnetic lift.step')).val().Solids()
def ext(b):return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],3)
for i,g in enumerate(bed[:16]):
 print(i,len(g.Faces()),ext(g.BoundingBox()))
 if i in [3,4,7,9]:
  for f in sorted(g.Faces(),key=lambda f:-f.Area())[:20]:
   print(f.geomType(),round(f.Area(),2),ext(f.BoundingBox()))
