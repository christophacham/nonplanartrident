from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
out=Path('Trident V29 - Open magnet.zip')
files=['Read me.md','Magnet section.png','Magnet section.pdf','Front slide.png','Stress.png','Slide motion.mp4','Comparison.csv','Parts list.csv','Pull study.csv']
files+=list(Path('.').glob('*.step'))+list(Path('Fit prints').glob('*.stl'))+list(Path('Parts').glob('*.step'))
with ZipFile(out,'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
 for f in files:z.write(f)
 for f in ['simple.py','test.py','export.py','fe.py','verify.py','movie.py','contact.py','model.py','gap_estimate.py','section.py','compare.py','detail.py','check.log','contact.log','verified.log','export.log','pull.log','build.log','fe0.log','fe1.log','fe2.log']:
  z.write(f,'Study/'+f)
 for f in ['geometry.py','clearance.py','build.py']:
  z.write(Path('../../RatCurve rebuild/Trident 250 - Articulated mounts 30deg')/f,'Study/'+f)
 z.write('../../Voron-Trident/LICENSE','Study/Voron license.txt')
 z.writestr('Study/Run notes.txt',"""The STEP and STL files are self-contained. Geometry in millimetres. The V29 arms, cap and gauge can be regenerated with simple.py and geometry.py, Python 3.12, CadQuery 2.8, NumPy and SciPy. In Study run
python -c "from simple import *; Path('Parts').mkdir(exist_ok=True);step(endcap(),'Parts/Cap');step(one(leaf().intersect(box(-25,TIP+1,-19,19,-14.,11))),'Parts/Bench gauge');[step(install(i),'Parts/A%d'%i) for i in range(3)]"
python contact.py
python model.py
python fe.py 0 2.0 Parts/A0
python fe.py 1 2.0 Parts/A1
python fe.py 2 2.0 Parts/A2
The finite element scripts also need Gmsh, scikit-fem and threadpoolctl. The remaining assembly, comparison and rendering scripts document the design process. They use original project inputs including Onshape meshes, V28 files, and local Study, Stock and FullTilt caches. The charts and video are provided as rendered results. This package has no printer control or movement code.
""")
with ZipFile(out) as z:
 assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())
 print(out,len(z.namelist()),out.stat().st_size)
 print(z.namelist()[:22])
