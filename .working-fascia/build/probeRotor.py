from readbay import *
from math import hypot
for idx in [0,3,5]:
 a=c.Shape.importBrep('fan%d.brep'%idx)
 o,cx=(157.875 if idx==0 else (232.875 if idx==3 else 232.5)),(-11.0006 if idx<4 else -359.637)
 for face in a.Faces():
  if face.geomType()=='PLANE' and abs(face.Center().x-cx)<.01 and face.Area()>3:
   r=[hypot(y-o,z+551.9218) for x,y,z in [p.toTuple() for p in face.outerWire().sample(.004)[0]]]
   print(idx,face.Area(),min(r),max(r),bb(face))
 for t in [0,.01,.20,.4,.65,1.0]:
  f=a.intersect(c.Face.makePlane(80,80,(cx-.0005-t,o,-551.9218),(1,0,0)))
  rs=[hypot(y-o,z+551.9218) for e in f.Edges() for x,y,z in [p.toTuple() for p in e.sample(.03)[0]]]
  if rs:print(idx,t,round(min(rs),3),round(max(rs),3))
