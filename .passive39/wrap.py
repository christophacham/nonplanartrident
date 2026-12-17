from pathlib import Path
import re,zipfile,shutil,json
from urllib.parse import unquote
base=Path('../outputs/R2 250');d=base/'Passive Crossbow prototype'
r=d/'Source'/'Rebuilt'
if r.exists():
 assert json.load(open(r/'dims.json'))==json.load(open('dims.json'))
 shutil.move(r,'verified-rebuild')
shutil.copy2('notes.md',d/'Read me.md')
p=base/'Read me.md';txt=p.read_text();key='## Crossbow C in Main · V21'
if '## Passive Crossbow bench' not in txt and key in txt:
 txt=txt.replace(key,'''## Passive Crossbow bench · V22

[Tab 39](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/1f16b22564d83a9543df7888) · [Prototype and assembly notes](Passive%20Crossbow%20prototype/Read%20me.md) · [Cycle preview](Passive%20Crossbow%20prototype/Explore%20the%20motion.html)

The separate spring-return prototype has three printed parts. Edit Passive cutter cycle 1 to see approach at 0, pin down at 25, press at 50, release at 75 and return at 100. The printer still uses the servo assembly in 36.

'''+key)
 p.write_text(txt)
for link in re.findall(r'\]\(([^)]+)\)',(d/'Read me.md').read_text()):
 if not link.startswith('https:'):assert (d/unquote(link)).exists(),link
zfile=base/'V22 - Passive Crossbow prototype.zip'
with zipfile.ZipFile(zfile,'w',zipfile.ZIP_DEFLATED,compresslevel=6)as z:
 for f in sorted(d.rglob('*')):
  if f.is_file() and '__pycache__' not in f.parts:z.write(f,f.relative_to(base))
with zipfile.ZipFile(zfile) as z:print(len(z.filelist),zfile.stat().st_size,z.testzip())
