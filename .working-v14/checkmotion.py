from view import *
from pathlib import Path
import csv
d=S.cm({k:m for k,m in S.H.items() if k!='H50' and m.bounds[0,0]<-18 and m.bounds[0,1]<10 and m.bounds[1,2]>67})
lever=S.cm({'lever':S.H['H50']})
angles=[float(l.split()[2]) for l in (base.parent/'.working-servo/inspect2.log').read_text().splitlines() if l.startswith('arc ')]
def run():
 rows=[]
 for mode in ('Align','Lower','Press'):
  for u in np.linspace(0,1, 20 if mode=='Press' else 27):
   a=u*19 if mode=='Press' else 0.
   travel=13 if mode=='Align' else 13*(1-u) if mode=='Lower' else 0
   dy=14*(1-u) if mode=='Align' else 0 if mode=='Lower' else np.interp(a,np.arange(20),angles)
   p=home+[0,dy,0]
   lever.set_transform('lever',S.rot(a))
   def gap(key,det):
    return det.min_distance_single(chips[key],transform=T(-p)@mm(key,travel))
   vals=[gap(15,lever),gap(15,d),gap(14,d),gap(14,lever),gap(16,lever)]
   rows.append([mode,13-travel,round(a,3),dy,*vals])
  print(mode,np.round(np.array([q[4:]for q in rows if q[0]==mode]).min(0),4),flush=True)
 with open(out/'V14 motion samples.csv','w',newline='') as f:
  r=csv.writer(f);r.writerow(['Stage','Drop mm','Trial lever angle deg','Rearward offset mm','Pin to lever mm','Pin to head mm','Slide to head mm','Slide to lever mm','Spring to lever mm'])
  for q in rows:r.writerow([q[0],*np.round(q[1:],4)])
run()
