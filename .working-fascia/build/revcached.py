from flushside import *
from pathlib import Path
for f in Path('../../outputs/R2 250/Source/cache').glob('base*.brep'):
 q=c.Shape.importBrep(str(f))
 print(f.name,len(q.Solids()),bb(q))
