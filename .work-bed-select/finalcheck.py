from parts import *
from pathlib import Path
import trimesh as tm
import math
from route import *
for p in Path('revised').glob('*.stl'):
 m=tm.load(p);print(p,m.is_volume,m.body_count,m.extents)
for f in Path('revised').glob('*.step'):
 s=cq.importers.importStep(str(f)).val()
 print(f,len(s.Solids()),'invalid',len([o for o in s.Solids() if not o.isValid()]))
 if f.name.startswith('20A '):
  for k,(r,v) in cables().items():
   n='BH02' if k==133 else 'BH04'; g=tube(v,r)
   print(n,'length',sum(e.Length()for e in bends(v,r)),'mins',min(e.radius() for e in bends(v,r) if e.geomType()=='CIRCLE'))
   print(n,'match', [i for i,p in enumerate(s.Solids())if np.linalg.norm(bb(p)-bb(g))<.001])
