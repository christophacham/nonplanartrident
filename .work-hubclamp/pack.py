from pathlib import Path
import os,json,hashlib,csv,zipfile
from pypdf import PdfReader
p=Path(os.environ['HC'])
m=p/'Simulation'
with (m/'Onshape results.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['Onshape 5K case','Pressure number','Pressure MPa','Area mm2','Lever mm','Force N','Bend moment Nm','Max pad movement mm','Max von Mises psi','Max von Mises MPa','Travel screenshot','Stress screenshot'])
 for n,i,load,u,s,d,v in [('A flat 100 N',1,100,.697,112600,'Flat','StressA'),('B clamp 100 N',2,100,.03674,6352,'Sides','StressB'),('B 48 N',2,48,.01764,3049,'B48','Stress B48'),('B 134 N',2,134,.04923,8512,'B134','Stress B134')]:
  imgs=['Views/Onshape '+x+'.jpg' for x in (d,v)]
  assert all((p/q).is_file()for q in imgs)
  w.writerow([n,i,load/100,100,100,load,load/10,u,s,round(s*.006894757293,3),*imgs])
with (p/'Checks/Bolt region results.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['Part','Mesh mm','Tetrahedra','Equivalent movement mm','99th percentile MPa','Peak MPa','Relative residual'])
 for k in sorted((p/'Checks').glob('hub*-base-*.json')):
    r=json.loads(k.read_text())
    w.writerow([r['part'],r['mesh_mm'],r['tets'],r['work_Nmm']/100,r['vm99_MPa'],r['peak_MPa'],r['residual']])
assert (p/'Checks/hubB.step').read_bytes()==(p/'Parts/Hub.step').read_bytes()
pdf=PdfReader(str(next(p.glob('5E*.pdf'))));assert len(pdf.pages)==11
print('pages',len(pdf.pages),'links',len([a for page in pdf.pages for a in page.get('/Annots',[])]))
assert '0.0367' in pdf.pages[8].extract_text()
z=p.with_suffix('.zip')
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as f:
 for k in sorted(p.rglob('*')):
    if k.is_file():f.write(k,k.relative_to(p.parent))
with zipfile.ZipFile(z)as f: print('archive',z.stat().st_size,len(f.namelist()),f.testzip())
