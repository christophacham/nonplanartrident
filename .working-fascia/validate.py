from model import *
s=c.Shape.importBrep('all.brep')
display=[q.translate((195,9,-1)) for q in load(52)]
for i,q in enumerate(display):
 x,X,y,Y,z,Z=bb(q)
 if x < -46 or X>46 or z< -576:
  d=s.distance(q)
  if d < 2 or i in [1,4,7,10]:
   print(i,round(d,6))
   if d<1e-6:
    for p in s.intersect(q).Solids(): show('Overlap',p)
c.Compound.makeCompound(display).exportStl('display.stl',tolerance=.05,angularTolerance=.18)
