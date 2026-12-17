from pathlib import Path
import zipfile,hashlib,shutil
src=Path('../../outputs/R2 250/74 Nozzle camera');dest=src/'Source';dest.mkdir(exist_ok=True)
for f in ['nozzle74.py','build74.py']:
 s=Path(f).read_text().replace("Path('../../outputs/R2 250/74 Nozzle camera')","Path(__file__).resolve().parent/'Generated'").replace("open('74.pkl','wb')","open(out/'74.pkl','wb')")
 (dest/f).write_text(s)
(dest/'requirements.txt').write_text('cadquery==2.8.0\nnumpy==2.5.5\ntrimesh==5.2.5\nscipy==1.18.1\n')
def pack():
 z=src.parent/'R2 250 - 74 Nozzle camera.zip'
 with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6)as f:
  for p in sorted(src.rglob('*')):
   if p.is_file() and p.suffix not in ('.pkl','.pyc') and 'Generated' not in p.parts:f.write(p,p.relative_to(src.parent))
 with zipfile.ZipFile(z)as f:print(len(f.namelist()),f.testzip(),z.stat().st_size)
if __name__=='__main__':pack()
