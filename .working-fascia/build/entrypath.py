from openrear import *
parts=loadb('52').Solids()[12:]
asm=c.Compound.makeCompound(parts)
asm.exportStl('bare52.stl',tolerance=.034,angularTolerance=.17)
tube=tr.load('bare52.stl')
for n in ['backlive','openlive']:
 b=tr.load(n+'.stl')
 cm=tr.collision.CollisionManager();cm.add_object('skirt',b)
 d=np.array([0,-np.sin(np.deg2rad(35)),np.cos(np.deg2rad(35))])
 for t in (0,.4,2,5,9,13,18,23,28,34,39,44,50,60,70):
  x=tr.transformations.translation_matrix(t*d)
  print(n,t,cm.in_collision_single(tube,transform=x),flush=True)
