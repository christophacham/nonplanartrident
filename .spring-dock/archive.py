from pathlib import Path
from urllib.parse import unquote
import csv,re,shutil,zipfile,json,math
d=Path('../outputs/R2 250');dest=d/'Spring return Crossbow';checks=dest/'Checks';checks.mkdir(exist_ok=True)
r=dest/'Source'/'Rebuilt'
if r.exists():
 assert json.load(open(r/'dims.json'))==json.load(open('dims.json'))
 shutil.move(r,'rebuild-verified')
for src,trg in [('playback/explained.mp4','Full toolhead.mp4'),('buildguide.md','Read me.md'),('report.md','Checks/Load checks.md')]:shutil.copy2(src,dest/trg)
for name in ('edge','engage','press'):
 shutil.copy2(name+'.csv',checks/(name+'.csv'))
 (dest/(name+'.csv')).unlink(missing_ok=True)
for src,target in [('ribfine','Slide results.txt'),('guidefine','Bracket results.txt'),('loaded.step','loaded.step'),('guide.step','guide.step'),('elastic.py','elastic.py'),('ll.log','Hold down check.txt'),('qc3.log','Assembly sweep.txt'),('val24.log','Tool and coil clearance.txt'),('park24.log','Parked clearance.txt')]:shutil.copy2(src,checks/target)
with open(checks/'Spring loads.csv','w') as f:
 w=csv.writer(f);w.writerow(['Vertical drop mm','Post centers mm','Length inside eyes mm','Extension mm','Tension N','Ideal X force from spring N'])
 for j in range(46):
  a=j/4;c=(15+a)*math.sqrt(2);e=c+4-20;force=.60+.089*e
  w.writerow([round(float(v),5)for v in (a,c,c+4,e,force,math.sqrt(2)*force)])
p=d/'Read me.md';txt=p.read_text()
if '## Passive Crossbow bench · V23' in txt:
 i=txt.index('## Passive Crossbow bench · V23');j=txt.index('## Crossbow C in Main · V21',i)
 p.write_text(txt[:i]+'''## Passive Crossbow bench · V24

[Open 39](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/1f16b22564d83a9543df7888) · [Spring, gauge and assembly](Spring%20return%20Crossbow/Read%20me.md) · [Motion](Spring%20return%20Crossbow/Full%20toolhead.mp4) · [Load checks](Spring%20return%20Crossbow/Checks/Load%20checks.md) · [V23 study](Stock%20head%20Crossbow/Read%20me.md)

V24 keeps the original head and the installed servo version. The separate passive dock uses a reinforced guide, slider and four identical spring spacers. Try the ESS 3688 spring on the fit strip before assembly. Use the V24 prints together.

'''+txt[j:])
for p in dest.rglob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if not link.startswith('https:'):assert (p.parent/unquote(link)).exists(),link
for p in dest.glob('*.3mf'):
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None and not any(k.endswith('.gcode') for k in z.namelist())
  print(p.name,len([k for k in z.namelist()if k.startswith('3D/Objects/') and k.endswith('.model')]))
zipfile24=d/'V24 - Spring return Crossbow.zip'
with zipfile.ZipFile(zipfile24,'w',zipfile.ZIP_DEFLATED)as z:
 for f in sorted(dest.rglob('*')):
  if f.is_file() and '__pycache__' not in f.parts:z.write(f,f.relative_to(d))
with zipfile.ZipFile(zipfile24)as z:print(len(z.namelist()),zipfile24.stat().st_size,z.testzip())
