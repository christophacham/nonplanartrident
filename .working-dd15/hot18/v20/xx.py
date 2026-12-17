from repos import *
from cut import *
g=rd('X1');print('fix',flush=True)
a=g.fix();print(a.ShapeType(),a.isValid(),len(a.Solids()),a.Volume(),flush=True)
if a.isValid():a.exportBrep('XF.brep')
m=tm.load('X1.stl')
for j in [-41.38,-41.25,-40.6,-39.6,-35,-10,20,21.29]:
 print(j,[a.round(2).tolist() for a in sections(m,j) if a[2]>=2.0][:10])
