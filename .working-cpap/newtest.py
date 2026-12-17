from frame import *
from lower import biarc,h
from route import *
a=biarc(h[-1])
print(520.3721627052422+sum(e.Length() for e in a))
print('Fixed',24+sum(e.Length() for e in a))
d=fixed()
g=mesh(sweep(a,9.5,7.5))
m=tm.collision.CollisionManager()
for k,i in d.items():
 if k.startswith('41/16'):continue
 if i.bounds[1,2]<-376 or i.bounds[0,2]>-179:continue
 m.add_object(k,i)
print('Lower',m.min_distance_single(g,return_name=True))
