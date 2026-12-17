import cadquery as cq
p=cq.importers.importStep('../outputs/R2 250/53 Bay equipment.step')
print(len(p.solids().vals()))
for i,v in enumerate(p.solids().vals()):
 b=v.BoundingBox()
 if abs(b.zlen-8.15)<.2 or (abs(v.Volume()-2100)<400 and b.xmin<-320):print(i,v.Volume(),b.center.toTuple(),b.xlen,b.ylen,b.zlen);v.exportBrep('w'+str(i)+'.brep')
