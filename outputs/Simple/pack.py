from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
files=['Read me.md','Front slide.png','Stress.png','Slide motion.mp4','Comparison.csv','Parts list.csv']+list(Path('.').glob('*.step'))+list(Path('Fit prints').glob('*.stl'))+list(Path('Parts').glob('*.step'))
p='Trident V28 - Printed slides.zip'
with ZipFile(p,'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
 for f in files:z.write(f)
 for f in ['simple.py','test.py','export.py','fe.py','gap.py','travel.py','verify.py','movie.py','extract.py','compare.py','detail.py']:
  z.write(f,'Study/'+f)
 for f in ['geometry.py','clearance.py','build.py']:
  z.write(Path('../../RatCurve rebuild/Trident 250 - Articulated mounts 30deg')/f,'Study/'+f)
 for f in ['testlatest.log','gaplatest.log','height.log','verified.log','exportlatest.log']:
  z.write(f,'Study/'+f)
 for f in ['fine0.log','fine1.log','fine2.log','stock0 2.0.log','stock2 2.0.log']:z.write(f,'Study/'+f)
 z.write('../../Voron-Trident/LICENSE','Study/Voron license.txt')
 z.writestr('Study/Run notes.txt',"""Local study scripts, Python 3.12 with CadQuery 2.8. The individual slides and cap can be generated with geometry.py and simple.py. For rerunning without the project files, make a Parts folder then run the following in this directory.
python -c "from simple import *; step(endcap(),'Parts/Cap'); [step(install(i),'Parts/A%d'%i) for i in range(3)]"
python fe.py 0 2.0 Parts/A0
python fe.py 1 2.0 Parts/A1
python fe.py 2 2.0 Parts/A2
The finite element script uses Gmsh, NumPy, SciPy, scikit-fem, threadpoolctl. The remaining scripts are for the original project workspace and depend on the original RatCurve and Voron STEP files, SIBOOR mesh export, local Study, FullTilt and Stock caches. They are included for inspection. Assembly STEP, STL, images and video open independently.
""")
with ZipFile(p) as z:
 assert z.testzip()==None
 print(len(z.namelist()),Path(p).stat().st_size)
 print(z.namelist()[:18])
