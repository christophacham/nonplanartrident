from readbay import *
import math
for i in [3,2]:
 o=get(51).Solids()[i];s=1 if i==2 else -1
 x=max(o.Faces(),key=lambda a:a.Area()).Center().x
 for j in ([8,9] if i==2 else [0,1]):
  a=c.Shape.importBrep('fan%d.brep'%j)
  front=(a.BoundingBox().xmin if s==1 else a.BoundingBox().xmax)
  shift=(-.36300074 if i==2 else 1.00000073)
  t=a.translate((shift,0,0))
  print(i,j,x,front,shift,flush=True)
  k=t.intersect(o)
  print('original unclipped',round(k.Volume(),2),len(k.Solids()),flush=True)
  h=t.intersect(c.Solid.makeBox(500,200,200,(-420,95,-650)).intersect(c.Solid.makeCylinder(28,20,(x,157.875 if i==3 else 157.5,-551.9218),(-s,0,0))))
  for q in k.Solids()[:4]:print(bb(q))
