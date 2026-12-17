from inspectbase import *
import trimesh as tr
b=c.Shape.importBrep('../black.brep')
sides={'cable tray':block(-138,-100,8,42,-577,-569),'saddle':block(-70,-57,-32,0,-581,-559),'lead bridge':block(-100.5,-97.5,-29,2.5,-579.7,-567.8)}
g=[(k,tr.load(k+'.stl')) for k in ['sweep','closed','newbody']]
for name,t in sides.items():
 sh=b.intersect(t)
 print('shape',name,bb(sh),sh.Volume())
 mesh(sh,'t'+name)
 m=tr.collision.CollisionManager()
 m.add_object(name,tr.load('t'+name+'.stl'))
 for k,s in g:
  print(name,k,m.min_distance_single(s))
