from fork import *
shape=trunk(11,0).fuse(half(7.25,0),tol=.00001)
air=trunk(9.55,1).fuse(half(5.95,1),tol=.00001)
print('outside air')
for g in air.cut(shape,tol=.00001).Solids():print(g.Volume(),bounds(g))
print('wall clearance from capped path')
r=air.intersect(box((-33.9,-100,101.85),(100,100,290)))
print('trunk outside',r.distance(cq.Compound.makeCompound(shape.Faces())))
print('riser')
s=read('PRight - swept riser')
for f in s.Faces():
 if f.Area()<3 or f.geomType()=='BSPLINE':print(f.geomType(),round(f.Area(),2),bounds(f))
