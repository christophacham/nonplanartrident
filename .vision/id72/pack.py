from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
dst=Path('../../outputs/R2 250/Industrial camera mounts')
zip_path=dst.parent/'R2 250 - Industrial camera mounts.zip'
assert (dst/'Inspect mounts.html').read_bytes()==Path('preview/index.html').read_bytes()
assert (dst/'CAD/72 IMX415 CEF.step').read_bytes()==Path('r7/72 IMX415 CEF.step').read_bytes()
assert (dst/'CAD/72G IMX415 - right cooler.step').read_bytes()==Path('r7/G - right upright mockup.step').read_bytes()
assert (dst/'Print/H2S - C E F G.3mf').read_bytes()==Path('r7-slice/studio.3mf').read_bytes()
assert (dst/'Print/H2S - Seat test.3mf').read_bytes()==Path('gauge-slice/studio.3mf').read_bytes()
files=sorted(p for p in dst.rglob('*') if p.is_file())
with ZipFile(zip_path,'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
 for f in files:z.write(f,f.relative_to(dst.parent))
with ZipFile(zip_path)as z:
 assert z.testzip()==None
 assert len(files)==len(z.namelist())
 for f in files:assert z.read(str(f.relative_to(dst.parent)))==f.read_bytes()
print(zip_path.resolve(),len(files),zip_path.stat().st_size)
print(*[str(p.relative_to(dst))for p in files],sep='\n')
