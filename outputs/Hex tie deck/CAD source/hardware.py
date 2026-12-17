from parms import *
import cadquery as cq, math
from math import sqrt
F=[cq.Shape.importBrep('new'+str(i)+'.brep').Solids()[0] for i in range(4)]
p=cq.Compound.makeCompound(F)
def tool(x,y):
 s=cq.Solid.makeCone(3.36,1.5,1.86,(x,y,.14)).fuse(cq.Solid.makeCylinder(1.5,6.14,(x,y,2)))
 if x==cx: return s
 nut=cq.Workplane('XY',origin=(x,y,5.4)).polygon(6,2*5.5/sqrt(3)).extrude(2.4).val()
 return s.fuse(nut)
tools=[tool(x,y) for x,y in holes]
hit=p.intersect(cq.Compound.makeCompound(tools))
print(len(tools),'screws plus end nuts interference',len(hit.Solids()),sum(a.Volume() for a in hit.Solids()),flush=True)
assert not hit.Solids()
for ix,(x,y) in enumerate(holes):
 print(ix,tuple(round(a,3) for a in (x,y)),end=' ')
 for z in [.55,6.85]:
  print([j for j in range(4) if F[j].isInside((x+4.3,y,z))],end=' ')
 if x==cx:
  pilot=cq.Solid.makeCylinder(2.199,5,(x,y,4))
  envelope=cq.Solid.makeCylinder(2.5,4,(x,y,5))
  assert not p.intersect(pilot).Solids()
  assert not cq.Compound.makeCompound([F[i] for i in (0,2,3)]).intersect(envelope).Solids()
  skirt=cq.Solid.makeCylinder(4.4,4,(x,y,5)).cut(cq.Solid.makeCylinder(2.201,4,(x,y,5)))
  assert not skirt.cut(F[1]).Solids()
  print('Ø4.4 pilot, 5 mm depth, annular support through Ø8.8, no adjacent part interference')
 else:print('hex')
