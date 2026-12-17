from prod import *
from sweep import *
from prod import *
m=poseC(0);v=[mesh(g) for n,g,c in m]
fix=S.cm({n:v[i] for i,(n,g,c) in enumerate(m[:16])})
rotor=S.cm({m[i][0]:v[i] for i in range(16,20)})
hits=set()
gaps=[]
for h in np.arange(0,13.01,.125):
 matA=rotate(px,pz,rockerAngle(h))
 matD=rotate(shaftX,107,driverAngle(h)-driverAngle(0))
 for j in range(16,24):
  tr=matA if j<20 else matD
  d,name=client.min_distance_single(v[j],transform=tr,return_name=True)
  gaps.append((d,h,j,name))
  if d<=0:hits.add((j,'head',name))
  if j!=16:
   hit,who=fix.in_collision_single(v[j],transform=tr,return_names=True)
   if hit:hits.add((j,'fixed',str(sorted(who))))
  if j>=20:
   hit,who=rotor.in_collision_single(v[j],transform=np.linalg.inv(matA)@matD,return_names=True)
   if hit:hits.add((j,'rocker',str(sorted(who))))
print('hits',hits)
for j in range(16,24):
 print(j,min(e for e in gaps if e[2]==j))
