"""Crop of the production part containing all four seats and both ribs."""
import cadquery as cq
a=cq.Shape.importBrep('new0.brep')
t=a.intersect(cq.Solid.makeBox(56.5,51.5,39,(-184.5,-124.5,-1))).clean()
assert t.isValid() and len(t.Solids())==1
b=t.BoundingBox(); print('fit sample',b.xlen,b.ylen,b.zlen,t.Volume())
t.exportStl('results/BLDC fit sample.stl',.016,.095)
