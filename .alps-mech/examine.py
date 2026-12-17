import sys
sys.path.insert(1,'../.alps-lift')
from prototype import *
a=core()
for i in [13,5,19,8,12]:
 n,c,g=a.cad[i]
 print(n)
 for e in g.Edges():
  if e.geomType()=='CIRCLE' and e.radius()>.6 and e.Length()>e.radius()*5: print('  ',e.radius(),[round(j,3) for j in e.Center().toTuple()])
for i in [0,1]:
 g=loadshape(root/f'.working-cpap/31_{i}.brep').translate((.0295,0,48.5-35.496))
 print('fan',i)
 for e in g.Edges():
  if e.geomType()=='CIRCLE' and e.radius()>.6 and e.Length()>e.radius()*5: print('  ',e.radius(),[round(j,3) for j in e.Center().toTuple()])
