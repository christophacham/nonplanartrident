from prod import *
from env import S,rotate
g=body()
r=rock()
# Ignore only the intended pivot running face.
s=mesh(r.cut(rc(px,pz,21,5.5,5)).clean(),.002)
k=S.cm({'bracket':mesh(g,.002)})
gap=lambda h:k.min_distance_single(s,transform=rotate(px,pz,rockerAngle(h)))
ds=[(h,gap(h)) for h in np.linspace(0,13,261)]
print(min(ds[1:],key=lambda a:a[1]),'min from 1',min(ds[20:],key=lambda a:a[1]))
print(ds[:5])
print(sum(g<=0 for h,g in ds if h>0),'contacts after leaving seat')
assert all(g>0 for h,g in ds if h>0)
