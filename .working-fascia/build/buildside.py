from flushside import *
from spares import gasket
from sidehardware import sethw
from pathlib import Path
kit=c.Assembly(name='Trident R2 250 - flat side skirts')
for i,side,k in [(2,'Left','realSL'),(3,'Right','realSR')]:
 q=c.Shape.importBrep(k+'.brep')
 kit.add(q,name=side+' side skirt',color=c.Color(.15,.16,.17))
 print(side,q.isValid(),q.Volume(),flush=True)
 if i==3:
  for j in (0,1):kit.add(gasket(j),name='Fan spacer '+str(j+1),color=c.Color(.21,.22,.235))
for k in [0,1,2,3,5,6,8,9]:
 a=c.Shape.importBrep('fan%d.brep'%k)
 if k in [5,6,8,9]:a=a.translate((-.363001472,0,0))
 a.exportStl('sidefan%d.stl'%k,tolerance=.023,angularTolerance=.12,relative=False)
fn='flankpack/Flat side skirts and spacers.step'
kit.export(fn)
objs=c.importers.importStep(fn).val().Solids()
for o in objs:print('step',o.isValid(),o.Volume(),bb(o))
assert len(objs)==4 and all(p.isValid() for p in objs)
