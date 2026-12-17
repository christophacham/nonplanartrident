import cadquery as cq
import numpy as np
s=cq.importers.importStep('nozzle.step')
for i,m in enumerate(s.solids().vals()):
 b=m.BoundingBox()
 if max(b.xlen,b.ylen,b.zlen)>2:print(i,np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],2),round(m.Volume(),1))
