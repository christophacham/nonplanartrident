import cadquery as cq, math,numpy as np,csv
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
def bound(s):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(s.wrapped,b,False,False);return b.Get()[2]
solids=[cq.Shape.importBrep('../.working-cpap/31_%d.brep'%i)for i in [55,54,50]]
for s in solids:print(s.isValid(),bound(s),len(s.Solids()))
z0=bound(solids[0])
with open('out/09 Tip envelope.csv','w')as f:
 w=csv.writer(f);w.writerow(['Tilt deg','Direction deg','Nozzle vertical threshold mm','Adjacent body vertical threshold mm','Governing vertical threshold mm'])
 for a,step in [(10,15),(15,10),(20,1)]:
  for h in range(0,360,step):
   axis=[-math.sin(math.radians(h)),math.cos(math.radians(h)),0]
   t=[z0-bound(s.rotate([0,0,0],axis,-a))/math.cos(math.radians(a))for s in solids[:2]]
   w.writerow([a,h,*t,max(t)])
for h in [0,90,180,270,305]:
 axis=[-math.sin(math.radians(h)),math.cos(math.radians(h)),0]
 for gap in [.2,.4]:
  slab=cq.Workplane('XY').box(80,80,5).val().translate((0,0,-2.5)).rotate((0,0,0),axis,20).translate((0,0,z0-gap))
  print(h,gap,[(round(s.intersect(slab).Volume(),8),round(s.distance(slab),6)) for s in solids[:2]])
