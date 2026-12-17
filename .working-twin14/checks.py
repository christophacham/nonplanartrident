from inspectfit import *
import pickle
import os
def compare():
 # hard slot bounds, dock, wire and 2 mm hex key access
 pieces=pose(13)
 post=next(m for j,n,c,b,m in S.hw(10) if j==480)
 keyenv=S.cm({'post':post})
 wire=next(g for g in cq.importers.importStep(str(out.parent/'V14 inside clips/37 Internal servo lead and 2020 clips.step')).val().Solids() if g.BoundingBox().zlen>300)
 print('Near cable',[(i,round(wire.distance(g.translate(tuple(offset))),3)) for i,(label,g,col) in enumerate(pieces) if i in [0,1,3,5,6,17+5]])
 for i in [0,2,3,19,20]:
  m=mesh(pieces[i][1]).apply_translation(offset)
  print(i,pieces[i][0],keyenv.min_distance_single(m),keyenv.in_collision_single(m))
 for n,(p,axis) in enumerate([((6.65,0,84.9),X),((6.65,0,146.4),X),((shaftX,.17,104.25),(0,-1,0)),((shaftX,.17,142.55),(0,-1,0)),((32,3.6,132.8),Z),((32,16.8,132.8),Z)]):
  tip=cyl(p,axis,1.16,54)
  mm=S.cm({str(i+':'+k) if type(i)==str else str(i):mesh(g) for i,(k,g,c) in enumerate(pieces) if i not in (2,3,4,5,8,9,17,18)})
  print('key',n,mm.min_distance_single(mesh(tip),return_name=True),mm.in_collision_single(mesh(tip),return_names=True))
 for lift in [0,6.5,13]:test(lift)
if __name__=='__main__':compare()
