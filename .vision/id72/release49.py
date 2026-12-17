from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import shutil
out=Path('../../outputs/R2 250')
base=out/'Industrial camera mounts'
archive=out/'R2 250 - Industrial camera mounts.zip'
s=base/'Source'
cad=base/'CAD'
prev=Path('beforeV49');prev.mkdir(exist_ok=True)
if not (prev/archive.name).exists():shutil.copy2(archive,prev/archive.name)
if (cad/'72 IMX415 CEF.step').is_file():shutil.move(cad/'72 IMX415 CEF.step',prev/'72 IMX415 CEF.step')
for f in Path('organized').glob('72*.step'):shutil.copy2(f,cad/f.name)
(s/'kit.py').write_text('''"""Export the four Onshape station files from the mounted camera assemblies."""
from fixtures import *
def export_stations(folder):
 for k, label in zip('CEFG',('rear left','front left','front right','right cooler')):
  target=folder/('72'+k+' IMX415 - '+label+'.step')
  (folder/(k+' mounted.step')).replace(target)
  solids=cq.importers.importStep(str(target)).solids().vals()
  assert len(solids)==36 and all(g.isValid() for g in solids), target
  print(target.name, len(solids), 'valid bodies', flush=True)
''')
(s/'build.py').write_text((s/'build.py').read_text().replace('from kit import combine','from kit import export_stations').replace(' combine(folder)',' export_stations(folder)'))
doc='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/'
w=doc+'w/3e161f1f36122bea34701aed/e/'
ids={'Main':'e1fc7d536dc0dd2fdafa8b66','C':'06dc2ca19b6770282879df0c','E':'251e457e86d134d6f9f79fff','F':'33e803051bbe02258fe76d0f','G':'86a3a8dda601fcb348a01cd7'}
lines=(base/'Read me.md').read_text().splitlines()
lines[2]=' · '.join('[%s](%s%s)'%(label,w,el) for label,el in ids.items())+' · [Saved version V49]('+doc+'v/9e36cdfd7699b8c9e99e3623/e/'+ids['Main']+')'
for j,line in enumerate(lines):
 if line.startswith('The two Onshape import features'):lines[j]='Each station reimported as a closed composite with 36 bodies. Centroids and volumes matched the 144 bodies in the previous installation. The rigid group holds the four stations together. Its fastened mate connects C to the R2 chassis. Onshape still indicates degrees of freedom on the four instances. The verified relationships are relative to the chassis.'
 if line.startswith('The **CAD** folder'):lines[j]='The **CAD** folder includes one standalone STEP per arm and four complete camera station STEP files in printer coordinates. A station includes the arm, its hardware and the camera. The stations are already installed in Main. Use **Print** for the oriented meshes and slicer projects.'
 if line.startswith('Onshape reported'):lines[j]=line.replace('The assembly was returned to Dual 4010.','The display presets were tested with CPAP and Dual 4010. The read-only version opened with CPAP selected.')
if not any('## Show and hide cameras' in l for l in lines):
 idx=lines.index('## Check the actual hardware')
 lines.insert(idx,'''## Show and hide cameras in Main

Expand **70 Cameras** in the main assembly. Hover over a station and click its eye to hide or show its camera, bracket and fasteners together. The folder eye toggles all four frame stations. For the nozzle sensor alone, expand the active DownDraft head, its 32 wave cover and **76 EZON camera**.

Use **Display states** on the assembly toolbar for saved combinations.

| State | Visible geometry |
|---|---|
| Cameras - All on | Printer, four frame stations and nozzle sensor |
| Cameras - All off | Printer with its cover and integral clip, all five cameras hidden |
| Cameras - Nozzle only | Printer and nozzle sensor, frame stations hidden |
| Cameras - Frame kit only | Four frame stations and their hardware in isolation |

The assembly constraints are in **70 Cameras - frame mates**. The five current camera models are in the document folder **70 Cameras**. Their source files are in **99 CAD imports - source files → 70 Cameras - STEP sources**. The retired 74 clamp is available in V48. V49 is the full document snapshot with the independent camera controls.
''')
(base/'Read me.md').write_text('\n'.join(lines)+'\n')
files=sorted(p for p in base.rglob('*') if p.is_file())
assert len(list(cad.glob('72*.step')))==4
for n in sorted(s.glob('*.py')):compile(n.read_text(),str(n),'exec')
for k in 'CEFG':
 t=next(cad.glob('72'+k+' *.step'))
 assert t.read_bytes()==(Path('organized')/t.name).read_bytes()
with ZipFile(archive.with_suffix('.partial'),'w',compression=ZIP_DEFLATED,compresslevel=7)as z:
 for f in files:z.write(f,f.relative_to(out))
with ZipFile(archive.with_suffix('.partial'))as z:
 assert z.testzip() is None and len(z.namelist())==len(files)
 for f in files:assert z.read(str(f.relative_to(out)))==f.read_bytes()
archive.with_suffix('.partial').replace(archive)
print(archive.resolve(),len(files),archive.stat().st_size)
