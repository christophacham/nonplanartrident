from scene39 import *
from itertools import combinations
ff,mm,dd=bodies()
g0=layout()
R=S.cm(meshgroup(ff))
spring0=springpieces(0)
def coll(g,k):
 b=bounds(g);a=bounds(k)
 if min(a[3:]-b[:3])<1e-4 or min(b[3:]-a[:3])<1e-4:return 0
 return abs(g.intersect(k).Volume())
for a,b in combinations(g0,2):
 vol=coll(a[2],b[2])
 if vol>1e-4:print('OVERLAP',a[1],b[1],round(vol,6),flush=True)
# Check every slider component and the translated lower eye against the support.
mv=meshgroup(mm+[('eye',spring0[1][2],steel)])
for k,m in mv.items():
 v=[(h,R.in_collision_single(m,transform=T(slide(h)),return_names=True))for h in np.linspace(0,13,261)]
 print(k,[e for e in v if e[1][0]][:3],flush=True)
for h in (0,6.5,13):
 coil=springpieces(h)[2][2]
 print('spring',h,coil.isValid(),min((v.distance(coil),n) for n,v,c in ff+[(n,v.translate(tuple(slide(h))),c)for n,v,c in mm]),flush=True)
