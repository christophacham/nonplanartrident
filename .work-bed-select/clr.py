from build import *
from route import *
from verify import mesh
from trimesh.collision import CollisionManager
m=list(moving())
B={k:bb(g,True) for k,n,g,c in m}
for a,n,g,c in m:
 if a not in ('h133','h234'):continue
 ca=CollisionManager();ca.add_object(a,mesh(g));print('lead',a,g.Volume())
 for b,j,h,e in m:
  if a==b or not ((B[a][1]>B[b][0]-2)&(B[b][1]>B[a][0]-2)).all():continue
  d=ca.min_distance_single(mesh(h))
  if d>1.4:continue
  print(a,b,j,'gap',round(d,3),flush=True)
  if d<.01:
   for s in g.intersect(h).Solids():print('CLASH',round(s.Volume(),4),bb(s).round(2))
