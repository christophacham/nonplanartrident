import re,urllib.parse,zipfile,struct,json,os,shutil
from PIL import Image
from pathlib import Path
p=Path('../outputs/R2 250/HeatCore ALPS lift')
for path in re.findall(r'\]\(([^)]+)\)',(p/'Read me.md').read_text()):
 if not path.startswith('http'):assert (p/urllib.parse.unquote(path)).is_file(),path
for f in p.glob('*.glb'):
 with f.open('rb') as s:
  k,v,n=struct.unpack('<4sii',s.read(12))
  assert k==b'glTF' and v==2 and n==f.stat().st_size
  l,t=struct.unpack('<ii',s.read(8))
  d=json.loads(s.read(l));assert len(d['meshes'])>0
for f in p.glob('*.png'):Image.open(f).verify()
print('Checked all file links, GLB structures and renders',flush=True)
with zipfile.ZipFile(p.with_suffix('.zip'),'w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
 for f in sorted(p.iterdir()):z.write(f,f.relative_to(p.parent))
with zipfile.ZipFile(p.with_suffix('.zip'))as z:
 assert z.testzip() is None
 print(len(z.namelist()),'files OK',p.with_suffix('.zip').stat().st_size)
