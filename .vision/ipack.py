from pathlib import Path
import shutil,zipfile
o=Path('../outputs/R2 250/IMX415 CEF')
src=o/'Source';src.mkdir(exist_ok=True)
for item in ['Lighting','LED cuts.csv']:
 p=o.parent/'ZEMNIO CEF'/item
 if p.is_dir():shutil.copytree(p,o/item,dirs_exist_ok=True)
 else:shutil.copy(p,o/item)
shutil.copy('imxpose.py',src)
lib=Path('zem.py').read_text()
s=Path('imx.py').read_text().replace('from zem import B,plane,cyl,cylinder,box,unit,tess,screws,X,Y,Z',"""X,Y,Z=np.eye(3)
metal='94a4ac'
ring='445260'
def unit(p):return p/np.linalg.norm(p)
"""+lib[lib.index('def plane('):lib.index('def camera(')]+lib[lib.index('def screws('):lib.index('def meshes(')]+lib[lib.index('def box('):lib.index('def check(')])
s=s.split("if __name__")[0].replace("Path('../outputs/R2 250/IMX415 CEF')","Path('Generated')")
s+=Path('ibuild.py').read_text().split('from imx import *')[1].split("pickle.dump(rec")[0]
s+="kit.export(str(out/'Cameras and brackets.step'))\n"
(src/'build.py').write_text(s)
(src/'requirements.txt').write_text('cadquery==2.8.0\nnumpy==2.5.5\ntrimesh==5.2.5\nscipy==1.18.1\n')
with zipfile.ZipFile(o.parent/'R2 250 - IMX415 cameras and lighting.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6)as z:
 for p in sorted(o.rglob('*')):
  if p.is_file() and '__pycache__' not in p.parts:z.write(p,p.relative_to(o.parent))
