from wire import *
import cadquery as cq
bed=cq.importers.importStep(str(next((src.parent/'Hybrid Main/CAD').glob('*installed.step')))).solids().vals()
print(len(bed));
for i,b in enumerate(bed):
 g=b.BoundingBox()
 if g.zmin<-495:
  print(i,np.round([g.xmin,g.ymin,g.zmin,g.xmax,g.ymax,g.zmax],1))
  if g.zmax>=-500 and g.zmin<-500:
   vs,fs=b.tessellate(.04,.15)
   m=tr.Trimesh([p.toTuple()for p in vs],fs,process=False);p=tr.intersections.mesh_plane(m,[0,0,1],[0,0,-501]).reshape(-1,3)
   if len(p):print('cross',np.round(np.r_[p.min(0),p.max(0)],2))
