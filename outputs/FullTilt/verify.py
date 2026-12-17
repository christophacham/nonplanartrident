from load_cases import *
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
def read(path):return list(csv.DictReader(open(path)))
for name in ['18 payload','36 payload']:
 w,m,b=cases[name]
 g=[q for q in read('Growth.csv') if q['case']==name]
 assert len(g)==201
 assert next(float(q['height_mm']) for q in g if float(q['min_with_hot_pull_N'])<=0)==(145 if m==18 else 133)
 q=static(30,np.arange(720)*.5,200,m)
 assert abs(q.sum(1)-(m+2)*9.81).max()<1.e-8
 assert abs(q[:,2].max()-(156.075 if m==18 else 301.749))<.001
 print(name,'max / min',q.max(),q.min())
 for a,d in [(30,340),(30,30.5),(10,340)]:
  print(a,d,static(a,d,200,m))
assert len(read('Motion.csv'))==5475 and len(read('Clearance.csv'))==22320
for i in FE:assert len(i)==23 and np.all(np.diff(i[:,0])>0)
with ZipFile('Trident-18-and-36-kg.zip','w',compression=ZIP_DEFLATED) as z:
 for path in [*Path('.').glob('*.csv'),*Path('.').glob('*.md'),*Path('.').glob('*.py'),*map(Path,['envelope.log','loads.log','limits.log','stops.log','../Study/forces.py','../Study/gap_estimate.py','../../RatCurve rebuild/Trident 250 - Articulated mounts 30deg/geometry.py','../../RatCurve rebuild/Trident 250 - Articulated mounts 30deg/clearance.py'])]:
  z.write(path,path.name)
with ZipFile('Trident-18-and-36-kg.zip') as z:assert z.testzip() is None
