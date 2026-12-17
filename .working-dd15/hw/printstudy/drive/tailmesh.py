import os
from pathlib import Path
source=Path(os.environ['ROOT'])/'FYSETC StealthChanger/source'
script=source/'extract_official_shuttle.py'
code=script.read_text().split('for i in selected:')[0]
assert 'write_stl' not in code
exec(code.replace('Path(__file__).parent','source'))
import trimesh as tm,numpy as np
for k in [2,3,8,9,69]:
 collect(k); name,tris=parts[-1]
 v=np.array(tris).reshape(-1,3)+[3.815,5.6,-3.161]
 m=tm.Trimesh(v,np.arange(len(v)).reshape(-1,3))
 print(k,name,m.bounds.round(3).ravel(),len(tris));m.export(f'tail{k}.stl')
