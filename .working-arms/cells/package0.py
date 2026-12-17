import numpy as np
from pathlib import Path
import csv,zipfile,shutil,json,re
d=Path('kit')
root=Path('../../outputs/R2 250')
target=root/'Cellular bed arms'
target.mkdir(exist_ok=True)
with open(d/'Relative response.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Design','Mount','Mesh target mm','Density exponent','Ratios vs 40% compact','Vertical level','Vertical inward 28','Vertical outward 11','Lateral inward 28','Opposed inward 28','Mises P99.5 level','Mises P99.5 inward 28','Mises P99.5 outward 11','Mises P99.5 lateral','Mises P99.5 opposed'])
 def row(ver,label,k,pow=1.5):
  size=1.89 if ver.startswith('T') and k==2 else 1.9
  def vals(name,sz):
   a=np.load(f'energy{name}{k}_{sz}_{pow}.npz');return np.r_[a['scores'],a['stress']]
  v=vals(ver,size)/vals('y_4_5_40',1.9)
  print(label,k,np.round(v[:5],3))
  w.writerow([label,'Rear' if k else 'Front',size,pow,'1 = reference',*np.round(v,4)])
 for name,label in [('y_4_5_40','40% reference'),('y','Direct 0%'),('T_4_7','Triangle ribs'),('H_4_7','Hex ribs'),('V_P','Reinforced'),('V_L','Light')]:
  for k in [0,2]:row(name,label,k)
 for p in [1.15,1.9]:
  for k in [0,2]:row('V_Max','Reinforced sensitivity before round trip',k,p)
for p in d.rglob('*'):
 if not p.is_file() or 'Rebuilt' in p.parts:continue
 if p.suffix=='.3mf':
  with zipfile.ZipFile(p) as z:
   assert not z.testzip() and not any(k.endswith('.gcode') for k in z.namelist())
   j=json.loads(z.read('Metadata/project_settings.config'));config=z.read('Metadata/model_settings.config').decode()
   assert j['enable_support']=='0' and j['sparse_infill_density']=='0%' and j['printer_model']=='Bambu Lab H2S'
   assert config.count('modifier_part')==(6 if 'Reinforced' in p.name else 3 if 'Light' in p.name else 0)
   print(p.name,j['wall_loops'],j['top_shell_layers'],re.findall('key="wall_loops" value="(.*?)"',config))
 output=target/p.relative_to(d);output.parent.mkdir(exist_ok=True);shutil.copy2(p,output)
archive=root/'R2 cellular arms - H2S.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(target.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(target))
with zipfile.ZipFile(archive) as z:
 assert not z.testzip() and all(z.read(name)==(target/name).read_bytes() for name in z.namelist())
 print(archive,len(z.namelist()),archive.stat().st_size)
ref=root/'Read me.md'
s=ref.read_text()
key='## New lift hardware\n'
if key in s and 'Cellular%20bed%20arms' not in s:
 s=s.replace(key,key+'''
[Compare the 0% infill arms in 3D](Cellular%20bed%20arms/Compare%20arms.html) · [Bench-fit notes](Cellular%20bed%20arms/Read%20me.md) · [Cellular arms CAD and H2S projects](R2%20cellular%20arms%20-%20H2S.zip)

The cellular arms are a separate 70 mm guide-rod study. Use the Reinforced H2S project first. The 10.6 mm T8 bore and internal ribs differ from the earlier compact design. Neither prototype has replaced the installed lift.
''',1)
 ref.write_text(s)
