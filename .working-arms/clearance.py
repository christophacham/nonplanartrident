from testfit import *
L=inputs("y")
for k,ls in enumerate(L[1:]):
 g=ls[0][1]; print(k)
 for j in [7,8,10,12,14,16]:
  s=ls[j][1];b=s.Center()
  n=np.array(b.toTuple())
  v=sleeve(n,np.r_[DIR[k],0.] if j<9 else np.array([0,0,1]),2.5,-2.,2.)
  print(j,'boss to nut',round(v.distance(ls[30][1]),5),'to rod',round(min(v.distance(ls[i][1]) for i in [1,2]),5),'to screw',round(v.distance(tube(*NUT[k],-40,10,4.05)),5),'to mag',round(v.distance(ls[3][1]),4))
g=ls[30][1]
for f in g.Faces():
 if f.geomType()=='CYLINDER' and f.Area()>40:print(round(f.Area(),2),bbox(f))
for typ in [0,2]:
 g=cq.Shape.importBrep('y'+str(typ)+'.brep')
 tool=box(0,190,-55,55,-33,15)
 one(g.cut(tool)).exportStl('cross'+str(typ)+'.stl',.012,.09,relative=False)
for k in [0,2]:
 for j,(n,s,c) in enumerate(group(k)):
  if 1<=j<=8:loc(s,k).exportStl(f'old{k}_{j}.stl',.01,.12,relative=False)
cq.Solid.makeSphere(6.,angleDegrees1=-90,angleDegrees2=90).exportStl('ball.stl',.01,.1,relative=False)
