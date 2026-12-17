import zipfile,csv
from pathlib import Path
with zipfile.ZipFile('Trident V27 - Stock T.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as w:
 for f in sorted(Path('.').glob('*.step'))+sorted(Path('Parts').glob('*.step'))+sorted(Path('Bench fit only').glob('*.stl'))+[Path(f) for f in ['Start here.md','Stock T parts.csv','Stock T motion.mp4','View6.png','Arm deflection.png']]:w.write(f)
 for f in ['final260.log','run300.log','travelB.log','validation.log','validate.log','rfe0.log','rfe1.log','rfe2.log','bfe0.log','bfe2.log','load18.csv','load36.csv','motion.py','loads.log']:w.write(f,'Calculations/'+f)
with zipfile.ZipFile(w.filename) as z:
 print(z.testzip(),len(z.namelist()),Path(w.filename).stat().st_size)
with open('Stock T parts.csv') as f:print('BOM column counts',set(len(l) for l in csv.reader(f)))
