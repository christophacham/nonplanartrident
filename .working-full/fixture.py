from pathlib import Path
from zipfile import ZipFile
import io,trimesh as tr,numpy as np,pickle
dest=Path('../.working-full');obs={}
z=ZipFile(Path.home()/'Downloads'/'Trident R2 - Routed harness 62.zip')
for nm in z.namelist():
 k=nm.split(' - ',1)[1].split(' ')[0]
 if k.startswith('HX') or k.startswith('TD') or k in ['R1','R2','R3','R4','R5','R6']:
  if k in ['HX429','HX280','HX236','HX224','HX135']:continue
  m=tr.load(io.BytesIO(z.read(nm)),file_type='stl',process=False);obs[k]=(m.vertices,m.faces)
with open(dest/'newobs.pkl','wb')as f:pickle.dump(obs,f)
s=Path('scene.py').read_text().replace('static.vtp','../.working-full/fixture.vtp').replace('static.json','../.working-full/fixture.json').replace("open('obs.pkl'","open('../.working-full/newobs.pkl'").replace('def nearest(p):','def additional(p):').split('def audit(')[0]
s+="""
from scene import nearest as prev
def nearest(p):
 a=prev(p);b=additional(p)
 return a if a[0]<b[0] else b
"""
(dest/'nearestfix.py').write_text(s)
s=(dest/'solve.py').read_text().replace('from scene import nearest,audit','from nearestfix import nearest').replace('for k in ids:\n start', 'for k in ids:\n start')
(dest/'solve2.py').write_text(s)
