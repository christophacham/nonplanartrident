import shutil,zipfile,os,hashlib
from pathlib import Path
root=Path('../../../outputs/R2 250').resolve()
dest=root/'Four-wall truss arms'
backup=Path('../../.recovery').resolve()/'before-fit.zip'
backup.parent.mkdir(exist_ok=True)
names=['Compact bed arms','Cellular bed arms','R2 compact bed arms - H2S.zip','R2 cellular arms - H2S.zip','R2 250 - bed and cooling fit pack.zip','R2 magnetic lift - installed 15 deg.step','Bed sweep.csv','Motion results.txt','Source/Front left.step','Source/Front right.step','Source/Rear.step']
names+=['Bench fit/'+x for x in ['Front left R2 holder.stl','Front right R2 holder.stl','Rear R2 holder.stl','Rod and magnet gauge.stl','End cap x3.stl']]
edited=['20 R2 magnetic lift.step','Read me.md','Source/r2.py','Source/study.py','Four-wall truss arms/Read me.md','R2 four-wall truss arms - H2S.zip']
def paths(src):
 for name in src:
  f=root/name
  assert f.exists() and not f.is_symlink()
  if f.is_dir():
   yield from (a for a in f.rglob('*') if a.is_file())
  else:yield f
if __name__=='__main__':
 assert not backup.exists()
 remove=list(paths(names))
 with zipfile.ZipFile(backup,'x',zipfile.ZIP_DEFLATED) as z:
  for f in remove+list(paths(edited)):z.write(f,f.relative_to(root))
 with zipfile.ZipFile(backup) as z:
  assert z.testzip()==None and all(z.read(n)==(root/n).read_bytes()for n in z.namelist())
  print('validated recovery',len(z.namelist()),backup)
  for f in remove:
   assert z.read(str(f.relative_to(root)))==f.read_bytes()
   f.unlink()
 for name in names[:2]:(root/name).rmdir()
 shutil.copy2('20 R2 magnetic lift.step',root/'20 R2 magnetic lift.step')
 for fn in ['42 CPAP - hose and umbilical.step','Rear cable clip - four-wall lift.stl','Rear cable clip - four-wall lift.step','H2S - rear cable clip.3mf']:
  shutil.copy2(fn,dest/fn)
 # Load the only active holder definition whenever the local assembly is rebuilt.
 src=root/'Source/r2.py'
 old=src.read_text()
 new=old[:old.index('TIP=')]+'''TIP=47.35
import importlib.util
spec=importlib.util.spec_from_file_location('truss',HERE.parent/'Four-wall truss arms'/'Source'/'build.py')
truss=importlib.util.module_from_spec(spec)
spec.loader.exec_module(truss)
HALF=6.30
ZROD=-sqrt(7.5**2-HALF**2)
GAP=0.25
ZMAG=-6.-GAP
def bar():return box(-35.25,44.75,-5.,5.,ZMAG-3,ZMAG)
def endcap():return truss.cap()
''' +old[old.index('def pin('):old.index('def install(')]+'''def install(k):
 a=truss.arm(k==2)
 if k==1:a=one(a.mirror('XZ'))
 return put(a,k)
''' +old[old.index('def ring('):old.index("if __name__")]
 new=new.replace("3 x 110","3 x 70").replace("along(-23,87,","along(-23,47,").replace("'21486b'","'343840'").replace("'119d95'","'f00000'").replace("name+'.step'","name+'.step'")
 new+="""
if __name__=='__main__':
 L=parts()
 folder=HERE.parent/'Four-wall truss arms'
 export('20 R2 magnetic lift',placed(L))
 export('Four-wall truss arms/R2 truss lift - 15 degrees',placed(L,15,330))
 import shutil
 shutil.copy2(HERE.parent/'20 R2 magnetic lift.step',folder/'R2 truss lift - level.step')
"""
 new=new.replace("cq.Assembly(name=name)","cq.Assembly(name=Path(name).name)")
 src.write_text(new)
 ss=root/'Source/study.py';s=ss.read_text().replace("'40 Balanced twin 12032.step','41 Eco blower and PTFE.step'","'Nonplanar ducts/12032 pair - installed.step','41 Eco blower and PTFE.step','Four-wall truss arms/42 CPAP - hose and umbilical.step'").replace("HERE.parent/'Bed sweep.csv'","HERE/'Midstroke check.csv'")
 ss.write_text(s)
 print('superseded files removed from the active workspace',len(remove))
