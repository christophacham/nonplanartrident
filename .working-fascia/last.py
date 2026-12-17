from util import *
from layout import box
import trimesh as tr
s=c.Shape.importBrep("all.brep")
out=p/'Slim front'
# crop the working channel, leaving a solid tie base and removing overhanging remnants
s=s.intersect(box(-139.4,-48,-46,42,-586.01,-538.85)).clean()
for i,q in enumerate(s.Solids()):show(i,q)
g=max(s.Solids(),key=lambda v:v.Volume())
print(g.isValid());g=g.translate((93.7,2,586.0001))
g.exportStl("coupon.stl",tolerance=.025,angularTolerance=.12)
m=tr.load("coupon.stl")
print(m.is_volume,m.extents,m.bounds,len(m.split(only_watertight=False)))
