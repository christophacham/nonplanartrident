from pathlib import Path
import re,zipfile,shutil,json,csv
from urllib.parse import unquote
base=Path('../outputs/R2 250');d=base/'Crossbow M3 option'
ch=d/'Checks';ch.mkdir(exist_ok=True)
r=d/'Source'/'Rebuilt'
if r.exists():
 assert json.load(open(r/'dims.json'))==json.load(open('dims.json'))
 shutil.move(r,'verified-rebuild')
for src,dest in [('guide.md','Read me.md'),('playback/explained.mp4','M3 screw cycle.mp4'),('park4.log','Checks/Parked clearance.txt'),('val4.log','Checks/Tool access.txt'),('qc4.log','Checks/Guide travel.txt'),('fa.log','Checks/Coarse mesh.txt'),('fa2.log','Checks/Fine mesh.txt'),('loaded.step','Checks/loaded.step'),('elastic.py','Checks/elastic.py')]:
 shutil.copy2(src,d/dest)
for n in ['engage','edge','press']:
 shutil.copy2(n+'.csv',ch/(n+'.csv'));(d/(n+'.csv')).unlink(missing_ok=True)
p=d/'Source'/'rebuild.py';s=p.read_text()
if 'def shoulder_y(' in s:s=s[:s.index('def shoulder_y(')]+s[s.index('def curve('):]
if 'def inst2(' in s:s=s[:s.index('def inst2(')]+s[s.index("gph='364453'"):]
p.write_text(s)
(ch/'Load study.md').write_text('''# 39C load study

A linear solid model of the printed slider holds the two guide insert seats fixed and applies a 3 N spring pull, a 5 N pad load and a transverse screw contact load at Z 85 mm. The screw moment is transferred to two axial bands of the nose insert seat. No load-bearing credit is given to the lower guide. Assumed effective modulus is 1,200 MPa and Poisson ratio 0.35.

| Trial lever force | Peak slider movement | Peak insert-seat movement | Peak equivalent stress |
|---|---|---|---|
| 0 N | 0.146 mm | 0.028 mm | 3.63 MPa |
| 10 N | 0.243 mm | 0.147 mm | 6.95 MPa |
| 20 N | 0.352 mm | 0.266 mm | 13.90 MPa |

These are fine-mesh estimates. At 10 N the coarse mesh gave 0.139 mm at the seat. Loads are illustrative. This is not a proof rating or a contact simulation. It omits thread wear, insert pullout, print anisotropy, hot creep and clearance in the printed bushings. Inspect the lever, measure actual force and confirm return before powered use.

For reproduction, run elastic.py from this directory with arguments loaded 1.05 or loaded 0.83. Dependencies are Gmsh, NumPy, SciPy, scikit-fem and PyAMG.
''')
p=base/'Read me.md';txt=p.read_text()
if '## M3 screw alternative · V28' not in txt:
 anchor='## Servo fallback · V21'
 if anchor in txt:txt=txt.replace(anchor,'''## M3 screw alternative · V28

[39C exploded view](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/63de5353e9b9c570508791eb) · [Build files](Crossbow%20M3%20option/Read%20me.md) · [Motion](Crossbow%20M3%20option/M3%20screw%20cycle.mp4)

The 39C bench uses standard Voron M3×5×4 inserts, M3×12 and M3×20 socket screws and printed guide bushings. Clear Explode screw and insert in M3 screw option 1 for the full motion demo. Keep the guide and slide together. The dowel version in 39B remains the installed dock.

'''+anchor)
 line='| 39B | Installed front-left passive dock. Park at 0 mm drop. |'
 if line in txt:txt=txt.replace(line,line+'\n| 39C | Alternate M3 screw bench. Tab 39D controls the motion and exploded view. |')
 p.write_text(txt)
for link in re.findall(r'\]\(([^)]+)\)',(d/'Read me.md').read_text()):
 if not link.startswith('https:'):assert (d/unquote(link)).exists(),link
items=[]
for p in d.glob('*.3mf'):
 with zipfile.ZipFile(p)as z:
  assert not z.testzip() and not any(k.endswith('.gcode') for k in z.namelist())
  print(p.name,len([k for k in z.namelist() if k.startswith('3D/Objects/') and k.endswith('.model')]))
zfile=base/'V28 - Crossbow M3 alternative.zip'
with zipfile.ZipFile(zfile,'w',zipfile.ZIP_DEFLATED)as z:
 for f in sorted(d.rglob('*')):
  if f.is_file() and '__pycache__' not in f.parts:z.write(f,f.relative_to(base))
with zipfile.ZipFile(zfile)as z:print(len(z.filelist),zfile.stat().st_size,z.testzip())
