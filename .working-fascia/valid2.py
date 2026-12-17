from model import *
s=c.Shape.importBrep('all.brep')
display=[q.translate((195,9,-1)) for q in load(52)]
c.Compound.makeCompound(display).exportStl('display.stl',tolerance=.04,angularTolerance=.13)
for i,q in enumerate(display):
 x,X,y,Y,z,Z=bb(q)
 if x < -46 or X>46 or z< -576:
  for d in s.intersect(q).Solids(): show(i,d)
