from join import *
s=loadb('openrear')
from pathlib import Path
for f in ['../wires','../flush/foot14','../flush/foot9','52','50','53','56']:
 if not Path(f+'.brep').exists():continue
 a=loadb(f)
 print(f,len(a.Solids()),flush=True)
 x=s.intersect(a)
 print(f,x.isValid(),len(x.Solids()),x.Volume() if x.Solids() else 0)
 for j,q in enumerate(x.Solids()):show(j,q)
