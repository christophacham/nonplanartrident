import cadquery as cq, numpy as np,math
from pathlib import Path
from mark import piece
base=Path('../.working-np-inlay')
out=Path('../outputs/R2 250/Direct cable drops')
for i,fn,holes in [(1,'deck0',[(-28.5,105,3),(-69,366,4),(-146,366,4)]),(2,'cut2',[(-373.2,256,3)])]:
 b=cq.Shape.importBrep(str(base/(fn+'.brep'))).Solids()[0]
 print(i,b.BoundingBox().center.toTuple(), b.Volume(),piece(i).volume,flush=True)
 for x,y,r in holes:
  v=b.Volume();o=cq.Solid.makeCylinder(r,12,(x,y,-510));b=b.cut(o).Solids()[0]
  e=[t for t in b.Edges()if t.geomType()=='CIRCLE'and math.hypot(t.Center().x-x,t.Center().y-y)<.005 and abs(t.radius()-r)<.01]
  assert len(e)==2,len(e)
  print('depth', (v-b.Volume())/(math.pi*r*r),flush=True)
  b=b.fillet(.6,e).Solids()[0];assert b.isValid()
 a=cq.Assembly(name='0%d - Vertical cable drops'%i)
 a.add(b,name='0%d Black'%i,color=cq.Color(.11,.11,.12))
 if i==2:
  for j,p in enumerate(cq.Shape.importBrep(str(base/'ink2.brep')).Solids()):
   a.add(p,name='Wave %d'%(j+1),color=cq.Color(.96,0.,0.))
 a.export(str(out/('0%d - Cable drops.step'%i)))
 b.exportBrep('new%d.brep'%i)
