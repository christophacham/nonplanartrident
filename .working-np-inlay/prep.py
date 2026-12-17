import cadquery as cq
from pathlib import Path
p=cq.importers.importStep('../outputs/R2 250/Heat-set deck/Heat-set deck - installed.step')
for i,m in enumerate(p.solids().vals()):
 b=m.BoundingBox()
 print(i,b.center.toTuple(),[b.xlen,b.ylen,b.zlen], m.Volume(),m.isValid(),flush=True)
 if b.xlen>150:
  m.exportBrep('deck%d.brep'%i)
