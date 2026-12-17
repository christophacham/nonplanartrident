from inspectbase import *
import trimesh as tr
a=near()
for i in [23,24,25,26,27,28,29,30,31,0,2,3,5]:
 mesh(a[i],'test'+str(i))
for n in ['sweep','closed','newbody']:
 s=tr.load(n+'.stl');m=tr.collision.CollisionManager();m.add_object(n,s)
 for i in [23,24,25,26,27,28,29,30,31,0,2,3,5]:
  k=tr.load('test%d.stl'%i)
  d=m.min_distance_single(k)
  if d<1.5:print(n,i,round(d,2))
