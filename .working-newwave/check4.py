import re,os,zipfile,numpy as np,json,shutil,sys
from pathlib import Path
from xml.etree import ElementTree as ET
import trimesh as tm; D=Path("new")
gcode=Path('trial/plate_1.gcode')
d=json.loads(Path('trial/result.json').read_text())
assert d['return_code']==0 and len(d['sliced_plates'])==1
with zipfile.ZipFile(next(D.glob('*.3mf'))) as z:
 assert z.testzip() is None and not any(k.endswith('.gcode') for k in z.namelist())
 cfg=json.loads(z.read('Metadata/project_settings.config'))
 assert cfg['printer_model']=='Bambu Lab H2S' and cfg['enable_support']=='0'
 assert cfg['printable_area']==['0x0','340x0','340x320','0x320']
 assert len(ET.fromstring(z.read('3D/3dmodel.model')).findall('.//{*}item'))==5
 assert len(ET.fromstring(z.read('Metadata/model_settings.config')).findall('.//plate'))==1
 for i in range(1,6):
  root=ET.fromstring(z.read(f'3D/Objects/object_{i}.model'))
  v=np.array([[float(q.get(k)) for k in 'xyz'] for q in root.findall('.//{*}vertex')])
  t=np.array([[int(q.get(k)) for k in ['v1','v2','v3']] for q in root.findall('.//{*}triangle')])
  m=tm.Trimesh(v,t)
  o=tm.load(sorted((D/'Print STLs').glob('*.stl'))[i-1])
  print(i,m.is_volume,round(m.volume-o.volume,3),m.extents)
  assert m.is_volume and m.body_count==1 and np.max(np.abs(m.extents-o.extents))<.005 and abs(m.volume-o.volume)<.1
lay=0;obj=None;extruded={};wid=.42;ty=''
for l in gcode.open():
 if l.startswith('; CHANGE_LAYER'):lay+=1
 if 'start printing object, unique' in l:obj=int(l.split()[-1])
 if 'stop printing object, unique' in l:obj=None
 if l.startswith('; FEATURE: '):ty=l[11:].strip()
 if l.startswith('; LINE_WIDTH:'):wid=float(l.split()[-1])
 if obj and l.startswith(('G1 ','G2 ','G3 ')) and ' E' in l:
  row={a:float(b) for a,b in re.findall(r'([XYE])(-?[.0-9]+)',l)}
  if row.get('E',0)>0 and ('X' in row and 'Y' in row):
   extruded.setdefault(obj,[]).append([row['X'],row['Y'],wid/2,lay])
for ID,e in extruded.items():
 arr=np.array(e);print(ID,'bounds',(arr[:,:2]-arr[:,2:3]).min(0),(arr[:,:2]+arr[:,2:3]).max(0),len(set(arr[:,3])))
 assert (arr[:,:2]-arr[:,2:3]).min()>8 and ((arr[:,:2]+arr[:,2:3]).max(0)<[332,312]).all()
assert len(extruded)==5
