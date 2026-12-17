from zipfile import ZipFile,ZIP_DEFLATED
from pathlib import Path
with ZipFile('Compact-Trident-study.zip','w',ZIP_DEFLATED) as z:
 for i,title in enumerate(('Front left','Front right','Rear')):
  z.write(f'C{i}.step',f'CAD/{title} compact.step')
  for k in ('2.0','2.7'):
   z.write(f'C{i}_{k}.csv',f'Analysis/{title} proposed {k} mm.csv')
  z.write(f'../FullTilt/FE{i}_2.0.csv',f'Analysis/{title} current 2 mm.csv')
 for f in ['Spacer.step','Rear compact - slide concept.step']:z.write(f,'CAD/'+f)
 for f in ['Comparison.csv','Start here.md','Rear-load-ramp.mp4','Stress-36kg.png','Stress-18kg.png']:z.write(f)
 for f in ['fits_new.log','test_new.log','compare.log','package.log']:z.write(f,'Analysis/'+f)
with ZipFile('Compact-Trident-study.zip') as z:print(z.testzip(),len(z.namelist()))
