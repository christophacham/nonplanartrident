from wingplates import *
from pathlib import Path
def checkclip(i):
 x,s,y,t=config(i)
 ms=[tr.load('sidefan%d.stl'%j).apply_translation((s*.8,0,0)) for j in ([5,6,8,9] if i==2 else [0,1,2,3])]
 for j in range(3):
  c0=tr.load('clamp%d%d.stl'%(i,j));cm=tr.collision.CollisionManager();cm.add_object('clip',c0)
  for k,o in enumerate(ms):
   dist,h=cm.min_distance_single(o,return_data=True)
   if dist<8:print(i,j,k,round(dist,4),'gap',flush=True)
  p=c.Shape.importBrep('clamp%d%d.brep'%(i,j))
  for k in [50,53]:
   o=c.Shape.importBrep('side50.brep') if k==50 else None
   if o is not None:
    q=p.intersect(o)
    if q.Solids():print('deck HIT',i,j,solids(q)[:3])
for i in [3,2]:checkclip(i)
