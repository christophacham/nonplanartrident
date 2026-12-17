from pathlib import Path
import subprocess,shutil,csv,re,zipfile,os
dest=Path('../outputs/R2 250')
a,b,c=[dest/x for x in ['IMX415 CEF','Rear camera 73','CEF observer']]
n=Path('nolit')
oldzip=dest/'R2 250 - Four cameras and lighting.zip'
target=dest/'R2 250 - Four frame cameras.zip'
assert not target.exists()
assert (n/'Placement.jpg').is_file()
def subject(f):return f.read_text()
meta=subject(a/'Read me.md').replace('IMX415 cameras and lighting','IMX415 frame cameras').replace('Nothing is mounted to the moving toolhead.','The separate nozzle camera is outside this frame kit.').replace('70 Cameras and lighting','70 Cameras').replace('Together they provide four cameras and six LED sections.','Together they provide four frame-mounted views.').replace(' The kit includes the six existing LED fixtures in their original locations. Print the wedges in Lighting only if starting a new build. LED cuts.csv gives their positions.','').replace('A local ray test used', 'The earlier optical study used').replace('camera fixtures and lights.', 'and camera fixtures. Its measurements predate the removal of the top-rail hardware.').replace('156 solids, including the 48 retained lighting solids','108 solids, with 36 per camera station').replace('without duplicating the existing lights','in the printer coordinate system')
meta2=subject(b/'Read me.md').replace('70 Cameras and lighting','70 Cameras').replace('both camera modules','the two frame camera modules').replace('C, E, F and the six LED sections','C, E and F')
rows=list(csv.reader((a/'Parts and host options.csv').open()))
rows=[row for row in rows if row[0]!='Strip']
for row in rows:
 row[-1]=row[-1].replace('20 screws for the four stations and six lights','8 screws for the four frame stations').replace('20 matching slot nuts','8 matching slot nuts')
assert sum(row[0]=='Optional hardware' for row in rows)==2
assert (n/'72 IMX415 CEF.step').read_bytes().count(b'MANIFOLD_SOLID_BREP(')==108
assert (a/'72 IMX415 CEF.step').read_bytes().count(b'MANIFOLD_SOLID_BREP(')==156
assert sorted(p.name for p in (a/'Lighting').iterdir())==[f'L{i} rail wedge.stl' for i in range(1,7)]
assert sorted(p.name for p in (a/'Klipper').iterdir())==['Setup.md','trident_lights.cfg']
with zipfile.ZipFile(oldzip)as prev:
 for f in [a/'72 IMX415 CEF.step',a/'LED cuts.csv',*list((a/'Lighting').glob('*')),*list((a/'Klipper').glob('*')),a/'Placement.jpg',a/'Read me.md',b/'Read me.md',a/'Parts and host options.csv']:
  assert prev.read(str(f.relative_to(dest)))==f.read_bytes(),f
 intro=prev.read('Start here.md').decode()
intro=intro.replace('Four cameras and six light sections','Four frame cameras').replace('70 Cameras and lighting','70 Cameras').replace('F at front right, all six LED sections','F at front right').replace('The combined 72 file already contains the lights.','The 72 file contains 108 camera and mounting parts. The separately supplied nozzle-camera assembly is outside this package.').replace(' The six individual lighting wedges are in IMX415 CEF/Lighting. [LED cuts](IMX415%20CEF/LED%20cuts.csv) total 450 mm.','').replace(' and the [lighting setup](IMX415%20CEF/Klipper/Setup.md) for the three proposed software-controlled zones','').replace('Device paths and pin assignments','Device paths')
(n/'Read72.md').write_text(meta)
(n/'Read73.md').write_text(meta2)
with (n/'Parts.csv').open('w')as f:csv.writer(f).writerows(rows)
updates={a/'72 IMX415 CEF.step':n/'72 IMX415 CEF.step',a/'Read me.md':n/'Read72.md',a/'Placement.jpg':n/'Placement.jpg',b/'Read me.md':n/'Read73.md',a/'Parts and host options.csv':n/'Parts.csv'}
remove=[a/'Klipper',a/'LED cuts.csv',a/'Lighting']
with zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED,compresslevel=6)as z:
 z.writestr('Start here.md',intro)
 for folder in [a,b,c]:
  for p in sorted(folder.rglob('*')):
   if p.is_file() and not any(p==x or x in p.parents for x in remove) and '__pycache__' not in p.parts:z.write(updates.get(p,p),str(p.relative_to(dest)))
with zipfile.ZipFile(target)as z:
 assert z.testzip() is None
 for f in z.namelist():
  assert not re.search('Klipper|LED cuts|Lighting|wedge.stl',f)
  if f.endswith(('.md','.csv','.step')):
   assert not re.search(rb'70 Cameras and lighting|trident_lights|LED (bar|strip|section|fixtures)|COB 4000K|rail wedge|six lights|lights to R2',z.read(f)),f
 print('Clean file verified',len(z.namelist()),target.stat().st_size)
for keep,f in updates.items():
 tmp=keep.with_name('.'+keep.name+'.pending')
 assert not tmp.exists()
 shutil.copyfile(f,tmp);os.replace(tmp,keep)
subprocess.run(['gio','trash','--',*[str(x)for x in remove],str(oldzip)],check=True)
assert all(not p.exists()for p in [*remove,oldzip])
print('Active kit synchronized with Onshape')
