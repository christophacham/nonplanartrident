from pathlib import Path
import cadquery as cq
base=Path('../outputs/R2 250')
for f in ('T-frame/T frame - saved tilt.step','Four-wall truss arms/R2 truss lift - 15 degrees.step','Inside bed cable cover/Inside cover - saved 15 degrees.step'):
 ss=cq.importers.importStep(str(base/f)).val().Solids()
 print(f,len(ss))
 for j,o in enumerate(ss):
  b=o.BoundingBox()
  print(j, ' '.join(str(round(v,1)) for v in (b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax,b.xlen,b.ylen,b.zlen)))
