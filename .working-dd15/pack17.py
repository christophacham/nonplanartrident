from pathlib import Path
import zipfile
out=Path('../outputs/DownDraft17')
with zipfile.ZipFile(out.with_suffix('.zip'),'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(out.rglob('*')):
  if f.is_file():z.write(f,f.relative_to(out.parent))
for f in [out/'DD17 - H2S.3mf',out.with_suffix('.zip')]:
 with zipfile.ZipFile(f) as z:
  assert z.testzip() is None
  print(len(z.namelist()),f,f.stat().st_size)
