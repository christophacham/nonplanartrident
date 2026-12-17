import cadquery as cq, math,numpy as np,csv
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
def bound(s):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(s.wrapped,b,False,False);return b.Get()[2]
solids=[cq.Shape.importBrep('../.working-cpap/31_%d.brep'%i)for i in [55,54,50]]
for s in solids:print(s.isValid(),bound(s),len(s.Solids()))
solids=[cq.Shape.cast(s.wrapped.Reversed()) if s.Volume()<0 else s for s in solids]
z0=bound(solids[0])
for h in [0,90,180,270,305]:
 axis=[-math.sin(math.radians(h)),math.cos(math.radians(h)),0]
 for gap in [.2,.4]:
  slab=cq.Workplane('XY').box(80,80,5).val().translate((0,0,-2.5)).rotate((0,0,0),axis,20).translate((0,0,z0-gap))
  print(h,gap,[(round(s.intersect(slab).Volume(),8),round(s.distance(slab),6)) for s in solids[:2]])
