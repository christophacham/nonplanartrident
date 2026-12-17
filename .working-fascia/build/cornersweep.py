from restore import *
for i in [2,3]:
 a=c.Shape.importBrep('realS'+('L' if i==2 else 'R')+'.brep')
 b=c.Shape.importBrep('ch'+('L' if i==2 else 'R')+'foot.brep')
 for v in [-.2,0,.2,.4,.6]:
  p=a.translate((0,v,0)).intersect(b)
  print(i,v,sum(q.Volume() for q in p.Solids()),flush=True)
