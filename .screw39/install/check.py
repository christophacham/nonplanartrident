import sys
from pathlib import Path
work=Path(__file__).resolve().parent
source=work.parent.parent/'outputs/R2 250/Crossbow M3 option/Source'
import shutil
if not (work/'source').exists():shutil.copytree(source,work/'source')
sys.path.insert(0,str(work/'source'))
from rebuild import *
def inspect():
 objs=layout(11)
 a=cq.Assembly(name='39E Crossbow - installed M3 dock')
 total=0
 for i,(t,n,g,c) in enumerate(objs):
  if i==0 or t>2:continue
  b=orient39(g).rotate((0,0,0),Z,180).translate((-350,18,-93.809))
  assert np.allclose(bounds(b),bounds(g.translate(tuple(offset))),atol=.0002)
  assert len(b.Solids())==1 and b.isValid(),n
  total+=1
  print(i,n,bounds(b),flush=True)
  a.add(b.Solids()[0],name=f'{i+1:02d} '+n,color=cq.Color(*[k/255 for k in bytes.fromhex(c)]))
 f=work/'39E Crossbow - installed M3 dock.step'
 a.export(str(f),write_pcurves=True)
 q=cq.importers.importStep(str(f)).val().Solids()
 assert len(q)==total==25 and all(s.isValid()for s in q)
 print('reimport OK',len(q))
inspect()
