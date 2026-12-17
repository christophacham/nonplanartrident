from pathlib import Path
import zipfile,hashlib
dst=Path('../../outputs/R2 250/78 DownDraft M3')
for name in ['78 Faceplate.stl','78 Bench sample.stl']:
 assert (dst/name).read_bytes()==(Path('v78/checksrc/Generated')/name).read_bytes()
for f in dst.glob('*.3mf'):
 with zipfile.ZipFile(f) as z: assert z.testzip()is None
archive=dst.parent/'R2 250 - 78 DownDraft M3.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6)as z:
 for p in sorted(dst.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(dst.parent))
with zipfile.ZipFile(archive)as z:print(len(z.namelist()),z.testzip(),archive.stat().st_size)
