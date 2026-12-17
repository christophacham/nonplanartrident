from util import *
s=c.Shape.importBrep("wires.brep")
for i,q in enumerate(s.Solids()):
 print(i,*bb(q))
 for u in load(52)[:12]:
  for j in q.intersect(u.translate((195,9,-1))).Solids():
   if j.Volume()>.00001: show('hit',j)
