from pathlib import Path
import os,zipfile
dir=Path(os.environ['R2']);out=dir/'Rear left flat bed';z=dir/'44 - Flat bed corner study.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=5)as f:
 for n in sorted(out.iterdir()):f.write(n,n.relative_to(dir))
with zipfile.ZipFile(z)as f:print('zip',f.testzip(),len(f.namelist()),z.stat().st_size)
