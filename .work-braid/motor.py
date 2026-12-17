import cadquery as cq
from parts import bb
g=cq.Shape.importBrep('../.working-dd15/hot18/stock55.brep').translate((-195.004,153.251,-204.809))
for i,p in [('7','../.work-head-select/cache/f5'),('6','../.work-head-select/cache/b18')]:
 a=cq.Shape.importBrep(i+'.brep');b=cq.Shape.importBrep(p+'.brep')
 for l,h in ([(a,g),(b,g)] if i=='7' else [(a,b)]):
  print('contact',[(s.Volume(),bb(s)) for s in l.intersect(h).Solids()])
