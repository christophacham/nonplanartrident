from pathlib import Path
import re,zipfile,shutil,json
from urllib.parse import unquote
base=Path('../outputs/R2 250');d=base/'Stock head Crossbow'
r=d/'Source'/'Rebuilt'
if r.exists():
 assert json.load(open(r/'dims.json'))==json.load(open('dims.json'))
 shutil.move(r,'verified-rebuild')
shutil.copy2('notes.md',d/'Read me.md')
p=base/'Read me.md';txt=p.read_text();key='## Passive Crossbow bench · V22'
if key in txt:
 i=txt.index(key);j=txt.index('## Crossbow C in Main · V21',i)
 p.write_text(txt[:i]+'''## Passive Crossbow bench · V23

[Tab 39](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/1f16b22564d83a9543df7888) · [Dock files and assembly guide](Stock%20head%20Crossbow/Read%20me.md) · [Cycle preview](Stock%20head%20Crossbow/Explore%20the%20motion.html)

The V23 bench uses the existing head and two frame-mounted prints. Keep the original plate and duct. The earlier V22 print kit is superseded. Edit Passive cutter cycle 1 for approach at 0, down at 25, press at 50, release at 75 and return at 100. Trial only. The printer still uses the servo assembly in 36.

'''+txt[j:])
for old in ('Passive Crossbow prototype','Passive drive study'):
 a=base/old/'Read me.md'
 if a.exists() and not a.read_text().startswith('> Superseded'):
  a.write_text('> Superseded for the original toolhead. This historical prototype used a replacement plate. Use [V23](../Stock%20head%20Crossbow/Read%20me.md) to keep the existing head.\n\n'+a.read_text())
p=d/'Source'/'rebuild.py'
p.write_text(p.read_text().replace("'roller':'C9D3DC',","").replace("'roller':'623 roller 3 x 10 x 4','roller screw':'M3 x 8 roller screw',",""))
for link in re.findall(r'\]\(([^)]+)\)',(d/'Read me.md').read_text()):
 if not link.startswith('https:'):assert (d/unquote(link)).exists(),link
zfile=base/'V23 - Stock head Crossbow.zip'
with zipfile.ZipFile(zfile,'w',zipfile.ZIP_DEFLATED,compresslevel=6)as z:
 for f in sorted(d.rglob('*')):
  if f.is_file() and '__pycache__' not in f.parts:z.write(f,f.relative_to(base))
with zipfile.ZipFile(zfile) as z:print(len(z.filelist),zfile.stat().st_size,z.testzip())
