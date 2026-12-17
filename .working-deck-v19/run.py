from conversion import *
from pathlib import Path
import sys
i=int(sys.argv[1])
old=deck()[i-1]
if not Path(f'v19part{i}.brep').exists():old.exportBrep(f'v19part{i}.brep')
res=old if i in [1,4] else convert(old, rear if i==2 else front)
print(i,'Delta mm3',res.Volume()-old.Volume(),'new',res.Volume(),bb(res),'valid',res.isValid(),len(res.Solids()),flush=True)
res.exportBrep(f'inserted{i}.brep')
res.exportStl(f'cadpart{i}.stl',tolerance=.013,angularTolerance=.10,relative=False)
