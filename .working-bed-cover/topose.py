from validate import *
for i,g in enumerate(cq.importers.importStep(str(D.parent/'20 R2 magnetic lift.step')).val().Solids()):
 if i in [78,95,96,97,98,99]:
  b=g.BoundingBox()
  print(i,*np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],5))
for i,g in enumerate(loadparts()): 
 b=g.BoundingBox(); print(i,*np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],5))
