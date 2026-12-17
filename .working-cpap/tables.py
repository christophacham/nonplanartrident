from pathlib import Path
import os, sys, csv, shutil, json
from setup import out
os.chdir('cfd');sys.path.insert(0,os.getcwd())
from pipe_read import pipe,names
from summary import case
rs=[pipe(n) for n in names]
with open(out/'Hose CFD.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rs[0].keys());w.writeheader();w.writerows(rs)
folder=out/'Simulation';folder.mkdir(exist_ok=True)
s=json.loads(Path('stats.json').read_text())
with open(out/'Pressure budget.csv','w') as f:
 w=csv.writer(f);w.writerow(['L/min','Mean 15mm air speed m/s','Head Pt Pa','Hose gradient loss Pa - 688.5 mm','Subtotal Pa','Bend and inlet scenario K=1 Pa total','Bend and inlet scenario K=2 Pa total'])
 for n,d in zip(['Q60','M110','Q160'],rs):
  dp=s[n]['dp'];v=d['flow']/60000/(3.141592654*.0075**2);h=d['DP']*.688466/.706466
  p=dp+h;w.writerow([d['flow']]+[round(z,2) for z in [v,dp,h,p,p+.6*v*v,p+1.2*v*v]]);print(n,dp,h,p,round(p+.6*v*v))
for n in ['geom.py','gen.py','gen_original.py','summary.py','analysis.py','pipe.py','pipe_read.py','Q60plot.npz','M110plot.npz','Q160plot.npz','Q110plot.npz','BB.npz','FB.npz','fork.stl','riser.stl','insert.stl','solve.sh','stats.json']:
 shutil.copy(n,folder/n)
for n in ['Q60','M110','Q160','Q110']+names:
 d=folder/'logs'/n;d.mkdir(exist_ok=True,parents=True)
 for f in ['check.log','flow.log','more.log']:
  if Path(n,f).exists():shutil.copy(Path(n,f),d/f)
 for q in ('flow.log','more.log'):
  if (d/q).exists():assert (d/q).read_text().strip().endswith('End')
 assert 'Mesh OK' in (d/'check.log').read_text()
os.chdir('..')
for k,f in [('motion496','Hose travel'),('bundled','Cable travel')]:
 shutil.copy(k+'.csv',out/(f+'.csv'));shutil.copy(k+'.npz',folder/(k+'.npz'))
