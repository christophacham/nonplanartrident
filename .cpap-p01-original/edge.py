from frame import *
d=fixed()
from route import *
# stiff cuff and the first bit of hose at the saved height, projected to machine left
m=d['10/488']
print('rail',m.bounds)
for key in ['PToolhead - flexible cuff 22 mm','PToolhead - red cuff band']:
 print(key, bounds(read(key)))
# configuration space at the tip of the cuff
mgr=tm.collision.CollisionManager()
mgr.add_object('rail',m)
for delta in [-125,-100,0]:
 p=head+u*12+b(delta,0,0)
 for R in [90,50,30,20]:
  a=arc(p,p+b(-R/sqrt(2),R*(1-1/sqrt(2)),0),p+b(-R,R,0))
  q=mesh(sweep([a],9.5))
  print(delta,R,mgr.in_collision_single(q),mgr.min_distance_single(q))
print('Plate',(d['20/0'].bounds))
