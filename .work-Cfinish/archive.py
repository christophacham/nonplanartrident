from pathlib import Path
from shutil import copy2
import re,zipfile
from urllib.parse import unquote
d=Path('../outputs/R2 250')
home=d/'Crossbow C unified'
for n,final in [('Fit','01 Fit'),('Graphite','02 Graphite'),('Red','03 Red'),('Fine','All parts')]:
 copy2(Path('Plate')/n/'check.3mf',home/('H2S - '+final+'.3mf'))
for f,t in [('up.png','Parked'),('down.png','Deployed'),('actual.png','Cutter contact')]:copy2(f,home/(t+'.png'))
for f in home.glob('*.3mf'):
 with zipfile.ZipFile(f)as z:
  assert not z.testzip() and b'M1006' not in z.read('Metadata/project_settings.config')
p=d/'Read me.md';s=p.read_text()
if '## Printed Crossbow C in Main · V17' in s:
 start=s.index('## Printed Crossbow C in Main · V17');end=s.index('\n\n',s.index('Double-click **Crossbow pin travel 1**',start))
 s=s[:start]+'''## Crossbow C in Main · V21

[Live dock](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f902ff0d6f43eb953ac14797) · [Saved V21 printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/360f1cef27037c72b7221203/e/e1fc7d536dc0dd2fdafa8b66) · [Fit plate](Crossbow%20C%20unified/H2S%20-%2001%20Fit.3mf) · [Assembly and print guide](Crossbow%20C%20unified/Read%20me.md) · [Motion study](Crossbow%20C%20unified/C%20-%20pivot%20cycle.mp4) · [V17 details](Printed%20Crossbow%20C/Read%20me.md)

The graphite bracket includes the curved pivot support and rounded stop. The red rocker carries the replaceable pin. The graphite adapter retains the stock single-arm MG90S horn. Check the horn on the fit plate, then check the 0.10 mm nominal side clearance by hand. The five heat-set inserts, two M3 T-nuts and internal cable with six clips stay in place.

Double-click **Crossbow pin travel 1** in tab 36. Preview 13 mm to deploy and return to 0 mm to park.''' + s[end:]
 p.write_text(s)
for link in re.findall(r'\]\(([^)]+)\)', (home/'Read me.md').read_text()):
 if not link.startswith('https:'):assert (home/unquote(link)).exists(),link
zfile=d/'V21 - Crossbow C.zip'
with zipfile.ZipFile(zfile,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(home.rglob('*')):
  if f.is_file() and '__pycache__' not in f.parts:z.write(f,f.relative_to(d))
with zipfile.ZipFile(zfile) as z:print(len(z.filelist),zfile.stat().st_size,z.testzip())
