from verify77 import *
from nozzle74 import bb
for k,m in (fixed|air|fan).items():
 b=m.bounds
 if b[1,2]<5 or b[0,2]>82 or b[0,1]>-10 or b[1,1]<-32:continue
 print(k,b.flatten().round(3))
for k in ['32_1','32_2','32_3','32_4','31_5','31_8','31_1']:
 g=cq.Shape.importBrep('../../.working-cpap/'+k+'.brep')
 print(k,bb(g).flatten().round(5))
 for e in g.Edges():
  if e.geomType()=='CIRCLE'and abs(e.Length()-math.pi*2*e.radius())<1e-4 and e.radius()>1.35:
   print(e.Center().toTuple()if False else np.array(e.Center().toTuple()).round(4),round(e.radius(),3))
