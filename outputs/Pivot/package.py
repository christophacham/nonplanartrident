import zipfile,pathlib
from pathlib import Path
with zipfile.ZipFile('Trident V26 - Captured pivots.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as w:
 for f in sorted(Path('.').glob('*.step'))+sorted(Path('Parts').glob('*.step'))+[Path(f) for f in ['V26 notes.md','Parts list.csv','Pivot motion.mp4','View6.png']]:w.write(f)
 for f in ['full.log','travel.log','out.log','fe0.log','fe1.log','fe2.log','load18.csv','load36.csv','motion.py','loads.log']:w.write(f,'Calculations/'+f)
with zipfile.ZipFile(w.filename) as z:
 print(z.testzip(),len(z.namelist()),Path(w.filename).stat().st_size)
