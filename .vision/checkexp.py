from pathlib import Path
import cadquery as cq
d=Path('../outputs/R2 250/Camera C - rear rail')
for file in [d/'C rear rail.step',d/'70 Internal vision - rear C.step',d.parent/'Internal cameras'/'70 Internal vision.step']:
 s=cq.importers.importStep(str(file)).solids().vals()
 print(file,len(s))
 for j,g in enumerate(s):
  b=g.BoundingBox()
  if len(s)==10 or j in range(20,30) or (b.ymin>360 and b.xmin<-90):print(j,[round(a,2)for a in [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]])
