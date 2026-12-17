from design import *
from export import models
p=cq.Shape.importBrep('new.brep')
for i in [-51.85,51.85]:
 for t in [20.23,71.23]:
  for reach,r in [(-17,2.7),(-100,2.0),(-100,2.65)]:
   d=cq.Solid.makeCylinder(r,-12.82-reach,(i,-t,reach)).rotate((0,0,0),(1,0,0),35).translate((0,-4.441,-521))
   assert len(p.intersect(d).Solids())==0
print('Display screws OK')
o=tr.load('live.stl');cm=tr.collision.CollisionManager();cm.add_object('live',o)
for n in ['leftshell','rightshell','leftpad','rightpad']:
 t=tr.load(ref/(n+'.stl'));print(n,cm.min_distance_single(t))
 assert not cm.in_collision_single(t)
for n,t in models().items():
 if not n.startswith('USB '):continue
 for d in np.arange(0.,48.51,.5):
  a=tr.transformations.translation_matrix([0,d,0]);assert not cm.in_collision_single(t,transform=a),(n,d)
 print(n,'rear access clear')
print('PASS')
