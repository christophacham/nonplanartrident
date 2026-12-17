"""Optional go/no-go template and the last 3 duct outlets, same bed orientation."""
from runmesh import *
# Clip the fan interface to the 3 rear screw seats and top socket lip.
# Keep a continuous rectangular datum and an open window for viewing the blower outlet.
g=one(s.intersect(box(-10,34,-71,71,67,195.6)))
g=g.cut(box(-10,-2.3,-37,37,82,179),box(-10,-2.3,-31,31,72,187)).clean()
b=printed(one(g))
def stl(s,f):
 b=s.BoundingBox()
 exportmesh(s.translate((-b.xmin,-b.ymin,-b.zmin)),'Test/'+f+'.stl')
Path('Test').mkdir(exist_ok=True)
stl(b,'Fan fit gauge')
c=one(s.intersect(box(-10,35,56.7,117,268,298)))
stl(printed(c),'Three outlets')
