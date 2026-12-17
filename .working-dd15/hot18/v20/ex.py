from repos import *
from cut import *
for k in ['X1','G0','L1','L50','L57','L31','L24','T5','T54','Ace9','Mze9']:
 g=rd(k);print(k,'size',box(g).round(6),g.isValid(),flush=True)
 if k=='X1':
  for i,a in enumerate(g.Shells()):
   print('shell',i,box(a).round(4),a.isValid(),len(a.Faces()),a.Closed(),flush=True)
   if a.Closed():
    u=cq.Solid.makeSolid(a)
    print('out',i,u.isValid(),u.Volume(),flush=True)
