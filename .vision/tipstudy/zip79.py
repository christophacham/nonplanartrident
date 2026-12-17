from pathlib import Path
import zipfile
d=Path('../../outputs/R2 250/79 Single screw camera')
for f in d.glob('*.3mf'):
 with zipfile.ZipFile(f) as z:assert z.testzip()==None
for f in d.glob('*.stl'):
 assert f.read_bytes()==(Path('v79/repro/Generated')/f.name).read_bytes()
p=d.parent/'R2 250 - 79 Single screw camera.zip'
with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED,compresslevel=5)as z:
 for f in d.rglob('*'):
  if f.is_file():z.write(f,f.relative_to(d.parent))
with zipfile.ZipFile(p)as z:print(z.testzip(),len(z.namelist()),p.stat().st_size)
