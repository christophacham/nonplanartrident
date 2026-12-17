import trimesh as tr,numpy as np
from pathlib import Path
b=tr.load('backlive.stl');m=tr.collision.CollisionManager();m.add_object('front',b)
for i in range(4):
 t=tr.load('../w%d.stl'%i)
 print('clearance',i,m.min_distance_single(t),flush=True)
 assert not m.in_collision_single(t)
v=tr.load('back06.stl')
# Compare the tessellations at a uniform surface sample and the vertices near the cut.
for a,b in [(v,b),(b,v)]:
 s=tr.sample.sample_surface(a,5000,seed=23)[0]
 d=tr.proximity.closest_point(b,s)[1]
 print('sampled distance',np.quantile(d,[.5,.95,.99,1]),flush=True)
 assert d.max()<.1
