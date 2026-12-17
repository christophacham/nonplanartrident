from model import *
s=c.Shape.importBrep('all.brep')
for i,q in enumerate(load(52)):
 u=q.translate((195,9,-1))
 for v in s.intersect(u).Solids():
  show('overlap '+str(i),v)
for i,q in enumerate(load(50)+load(56)+load(51)[1:]):
 u=q.translate((195,0,0))
 for v in s.intersect(u).Solids():show('overlap other '+str(i),v)
