from common import *
c=M(tm.load('volume.stl'))
for j in [36,37]:
 d=M(mk(j));s=1 if j==37 else -1
 for k in [0,.01,.05,.1,.25,.50,.75,1,1.5,2,3,4,5,7,9,11,13,15,17,19]:
  p=c.translate([0,-k,0])^d
  if p.volume()>.001:print(j,k,round(p.volume(),3),np.round(p.bounding_box(),2),flush=True)
