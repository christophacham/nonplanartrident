from d16 import *
from pm import bad
def assess(shape):
 print('body',len(shape.Solids()),shape.isValid(),shape.Volume(),box(shape))
 for i in [-1,1]:
  m=mk(36 if i<0 else 37);d=M(m)
  c=shape.intersect(cub(-20.3 if i<0 else 10,-10 if i<0 else 20.3,-20.68,-14.,12,23.30))
  cm=tm.collision.CollisionManager();cm.add_object('duct',m)
  for h in (c,c.intersect(cub(-22,22,-23,-15.9,14,22.36)),c.intersect(cub(-22,22,-23,-17.13,14,22.35))):
   p=mesh(h,.002)
   dist,dat=cm.min_distance_single(p,return_data=True)
   print(i,'contact',round(dist,5),dat.point('duct').round(4),'overlap',round((M(p)^d).volume(),5))
  print(i,'fan',c.distance(current(1)),c.distance(current(7 if i<0 else 3)),'screw',shape.intersect(screw(i)).Volume())
 for tol,ang in [(.004,.08),(.008,.12),(.012,.15),(.002,.09)]:
  shape=cq.Shape.cast(shape.wrapped)
  shape.exportStl('test16.stl',tolerance=tol,angularTolerance=ang,relative=False)
  p=tm.load('test16.stl');idx=bad(p)
  print('stl',tol,ang,len(p.faces),p.is_volume,p.body_count,p.volume,idx,flush=True)
  if p.is_volume and not idx:break
if __name__=='__main__':assess(cq.Shape.importBrep('root16.brep'))
