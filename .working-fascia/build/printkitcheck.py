from pathlib import Path
import zipfile, json,numpy as np,trimesh as tr
from livefinal import read
from collections import Counter
fs=dict(read('inboard hardware'))
ss=dict(read('concealed base'))
quant=Counter()
for n,t in fs.items():
 if 'M3 x' not in n:continue
 side='Left' if t.centroid[0]<-200 else 'Right'
 x0=-380 if side=='Left' else -10.0006
 d=1 if side=='Left' else -1
 outer=np.min(d*(t.vertices[:,0]-x0))
 center=t.bounds.mean(axis=0)
 yy=center[1]-(195 if side=='Left' else 195.375)
 zz=center[2]+551.9218
 short='M3 x 5' in n
 print(n,side,round(yy,3),round(zz,3),round(-outer,3))
 assert abs(abs(zz)-19)<.01 and abs((-outer)-(4.2 if short or side=='Left' else 3.2))<.01
 assert min(abs(yy-q) for q in ([-125,125] if short else [-75,0,75]))<.01
 quant[side,short]+=1
for hand in ['Left','Right']:
 assert quant[hand,True]==2 and quant[hand,False]==6
 for size in ['side','rear']:
  s=ss[hand+' '+size+' mesh - 0.8 mm']
  assert s.is_volume and abs(s.extents.min()-.8)<.0001
  print(hand,size,s.euler_number,s.volume)
  assert (2-s.euler_number)//2==(442 if size=='side' else 85)
for i,n in enumerate(['Left','Right','Rear','Mesh','Rear corners'],1):
 path=Path('upgrade')/f'0{i} - {n}.3mf'
 a=zipfile.ZipFile(path)
 assert a.testzip() is None and not any(k.endswith('gcode') for k in a.namelist())
 p=json.loads(a.read('Metadata/project_settings.config'))
 print(n,p['enable_support'],p['printer_settings_id'])
 if i<5:
  d=Path(('Uplate' if n=='Mesh' else 'Zplate')+n)
  with zipfile.ZipFile(d/'studio.3mf') as model:
   assert all(model.read(k)==a.read(k) for k in model.namelist() if not k.endswith('png'))
  r=json.loads((d/'result.json').read_text())
  print(r['return_code'],r['sliced_plates'][0]['total_predication'],r['sliced_plates'][0]['filaments'][0]['total_used_g'])
for f in Path('upgrade').glob('*.stl'):
 m=tr.load(f); assert m.is_volume and m.unique_faces().all() and m.nondegenerate_faces().all() and abs(m.bounds[0][2])<.001,f
