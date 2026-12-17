from cbuild import *
file='../outputs/R2 250/Hybrid Main/CAD/V37 Hybrid V2 installed.step'
solids=cq.importers.importStep(file).solids().vals()
camera(config[2])
for i,g in enumerate(solids):
 b=g.BoundingBox()
 if b.xmin<-210 and b.xmax>-315 and b.ymax>320 and b.zmax>-260:
  print(i,np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],2),flush=True)
  if b.xmin<-249 and b.xmax>-281 and b.ymax>370 and b.zmax>-208:
   g.exportBrep('v37-%s.brep'%i)
   for k,s,_,_ in parts:
    if s.distance(g)<3:print(k,s.distance(g),g.intersect(s).Volume(),flush=True)
