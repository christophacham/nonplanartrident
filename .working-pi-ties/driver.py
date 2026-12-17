from design import *
front=cq.Shape.importBrep('new.brep')
for x in [-147,-86,86,147]:
 for h,r in [(-523,2.95),(-518,1.55)]:
  exact=front.intersect(cq.Solid.makeCylinder(r,591+h,(x,0,-591)))
  print(x,h,'BRep',len(exact.Solids()),sum(i.Volume() for i in exact.Solids()),flush=True)
  d=tr.creation.cylinder(radius=r,segment=[[x,0,-591],[x,0,h]],sections=80)
  for n in (ref/'rimlive.stl','live.stl'):
   m=tr.load(n)
   u=m.intersection(d)
   print(str(n),u.volume,u.bounds,flush=True)
