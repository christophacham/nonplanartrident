from zipfile import ZipFile,ZIP_DEFLATED
from pathlib import Path
import json
fn=Path('Trident V31 - Balanced ducts.zip')
with ZipFile(fn,'w',ZIP_DEFLATED,compresslevel=7) as p:
 for f in ['Build notes.md','Flow/Read me.md','Flow/V30 vs V31.png','Flow/V31 airflow.png','Flow/Slots.csv','Flow/V30 slots.csv','Flow/Pressure sweep.csv','Twin ducts.png','V31 Twin 12032 - H2S.3mf','Twin 12032 - print twice.stl','Twin 12032 - single.step','NP250 - Twin 12032.step',*sorted(Path('Test').glob('*'))]:p.write(f)
 for f in ['twin.py','runmesh.py','installed.py','trial.py',Path('../../Dual Part Cooling/GDSTIME GDB1232 - Drawing Reference.step')]:p.write(f,'Source/'+Path(f).name)
 for f in ['checks.log','verify.log','coupon.log','build.log','slice.log','testslice.log']:p.write(f,'Checks/'+f)
 for d,name in [('validation','Housing'),('validation/test','Test pieces')]:
  f=Path(d)/'result.json';a=json.loads(f.read_text())
  assert a['return_code']==0 and a['sliced_plates'][0]['warning_message']==''
  p.write(f,'Checks/'+name+'.json')
with ZipFile(fn) as z:assert z.testzip()==None and len(z.namelist())==len(set(z.namelist()))
for f in [*Path('.').glob('*.3mf'),*Path('Test').glob('*.3mf')]:
 with ZipFile(f) as z:assert z.testzip()==None and not any('gcode' in j for j in z.namelist())
print(fn,fn.stat().st_size)
