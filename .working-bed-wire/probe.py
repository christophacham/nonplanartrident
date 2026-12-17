from pathlib import Path
import os, cadquery as cq,numpy as np,re
R=Path(os.environ['R'])
def ext(b):return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],3)
for fn in ['20 R2 magnetic lift.step','53 Bay equipment.step']:
 g=cq.importers.importStep(str(R/fn)).val().Solids()
 print(fn,len(g))
 for i,o in enumerate(g):
  if fn[0]=='2' and i==9:
   for f in o.Faces():
    if f.geomType()=='CYLINDER' and f.BoundingBox().ymax>257:print('heater wire',ext(f.BoundingBox()))
  if (i<16 if fn[0]=='2' else o.Volume()>85):print(i,ext(o.BoundingBox()))
