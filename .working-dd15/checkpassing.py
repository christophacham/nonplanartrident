from d16 import *
from smoothmesh import *
import sys
m=tm.load(sys.argv[1]);print(m.is_volume)
u=M(m)
print(u.status())
for j in [36,37]:
 d=M(mk(j));s=1 if j==37 else -1
 for k in [0,.01,.05,.1,.25,.50,.75,1,1.5,2,3,4,5,7,9,11,13,15,17,19]:
  p=u.translate([0,-k,0])^d
  if p.volume()>.0001:print(j,k,round(p.volume(),4),np.round(p.bounding_box(),2),flush=True)
