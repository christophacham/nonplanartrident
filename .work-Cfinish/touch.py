from prod import *
g=body();r=arm_pair()[0][1]
def stopface(o):
 return next(f for f in o.Faces() if f.geomType()=='PLANE' and abs(bounds(f)[2]-91.65)<.001 and abs(bounds(f)[5]-91.65)<.001)
face=stopface(g);reference=stopface(r)
print('at seat mm2',face.intersect(reference).Area())
for h in (0,.25,1,6.5,13):
 a=turn(reference,px,pz,rockerAngle(h))
 print('lift',h,'stop gap',a.distance(face),'arm angle',rockerAngle(h),'horn angle',driverAngle(h))
for j,(p,axis) in enumerate([((6.65,0,84.9),X),((6.65,0,146.4),X),((shaftX,11.63,93.15),Y),((shaftX,11.63,131.45),Y),((px,28.5,pz),Y)]):
 d=cyl(p,axis,1.16,52)
 for k,(n,a,c) in enumerate(poseC(13) if j<2 else fixtures()):
  if k==[2,3,6,9,15][j]:continue
  v=d.intersect(a).Volume()
  if v>1.e-5:print('Tool blocked',j,k,n,v)
