from clamp import *
from cap import stage_new
import render_fork as v
v.here=here
ps=stage_new()
rows=[(n,g.translate((195,-155.8,331)),c,m,-1)for n,c,m,l,g in join()]+ps[1:]
v.picture(v.resample(rows),'Rails and stops',(.35,-.53,.96),(0,1,0),1630,986,'eff4f6',1.07)
outer=max((f for f in clamp().Faces()if abs(f.Center().z-6)<.0001),key=lambda f:f.Area()).outerWire()
cq.exporters.exportDXF(cq.Workplane('XY').newObject([outer.translate((0,0,-6))]),'top.dxf',doc_units=4)
print('side mass g',sum(p.Volume()for n,c,m,l,p in join()[1:])*.00785)
print('top',outer.Length())
