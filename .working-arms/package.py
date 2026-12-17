import csv,json,zipfile,shutil
from pathlib import Path
import numpy as np
root=Path('../outputs/R2 250')
dst=root/'Compact bed arms'
dst.mkdir(exist_ok=True)
for n,src in [('Front left.png','iso0'),('Rear.png','iso2'),('Section.png','hollow0')]:
 shutil.copyfile(src+'.png',Path('kit')/n)
def results(path):
 d={}
 for line in Path(path+'.log').read_text().splitlines():
  if line.startswith('stats '):
   _,k,c,*v=line.split()
   d[k]=np.array(v,dtype=float)
 return d
coarse=results('iter')|results('xy')
with open('kit/Relative flex.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Mesh target mm','Core to skin E','Model','Mount','Level vertical %','Inward 28 vertical %','Outward 11 vertical %','Inward 28 lateral %','Inward 28 opposed loads %'])
 for h,c,d in [(2.8,.22,coarse),(1.9,.22,results('fine')),(2.8,.38,results('dense'))]:
  for s,v in d.items():
   if s[0] not in 'oacxy':continue
   w.writerow([h,c,dict(o='Existing',a='Full truss',c='Split rails',x='Windowed box',y='Compact box')[s[0]],'Front' if s[-1]=='0' else 'Rear',*np.round(100*v/d['o'+s[-1]],2)])
for p in Path('kit').rglob('*'):
 if p.is_dir() or 'Rebuilt' in p.parts:continue
 if p.suffix=='.3mf':
  with zipfile.ZipFile(p) as z:
   assert z.testzip()==None and not any(f.endswith('.gcode') for f in z.namelist())
   d=json.loads(z.read('Metadata/project_settings.config'))
   assert d['printer_model']=='Bambu Lab H2S' and d['enable_support']=='0' and d['wall_loops']=='4'
 out=dst/p.relative_to('kit')
 out.parent.mkdir(exist_ok=True)
 shutil.copy2(p,out)
archive=root/'R2 compact bed arms - H2S.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(dst.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(dst))
with zipfile.ZipFile(archive) as z:
 assert not z.testzip()
 assert all((dst/name).read_bytes()==z.read(name) for name in z.namelist())
 print(len(z.namelist()),archive.stat().st_size,z.namelist())
