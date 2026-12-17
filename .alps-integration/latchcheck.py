from local import *
from scipy.spatial.transform import Rotation
import csv
from itertools import product
from trimesh.transformations import rotation_matrix
def run():
 h=loadhead('head');t=loadmesh('mech','alps')
 print('recv',[(k,len(m.faces)) for k,c,m in h if 'Swing' in k],flush=True)
 car=bvh(combine(t));outlets=bvh(combine([a for a in h if 'Arc ' in a[0]]))
 plate=bvh(combine([a for a in h if '7075' in a[0]]))
 drive=next(m for k,c,m in h if 'Floating' in k);dog=bvh(next(m for k,c,m in t if 'Drive dog' in k))
 angles=np.arange(0.,11.6001,.1)
 rows=[]
 for n,c,m in h:
  if 'Swing' not in n:continue
  s=1 if n.endswith('R') else -1
  for a in angles:
   p=m.copy().apply_transform(rotation_matrix(np.radians(s*a),[0,0,1],[19.35*s,19.7,0]))
   r=bvh(p)
   rows.append((s,a,*[dist(r,z,[0,0,0])for z in (car,outlets,plate)]))
 print('swing minima',np.min(np.asarray(rows)[:,2:],0),flush=True)
 with open(out/'Latch sweep.csv','w')as f:
  w=csv.writer(f);w.writerow(['Side','Angle deg','To cartridge mm','To outlets mm','To receiver plate mm']);w.writerows(rows)
 q=[]
 for a in np.arange(0.,30.1,.25):
  p=drive.copy().apply_transform(rotation_matrix(np.radians(a),[0,1,0],[-5,0,87]))
  r=bvh(p)
  q.append((a,dist(r,dog,[0,0,0]),dist(r,dog,[0,2.10,0])))
 print('first projected dog contact',next((x for x in q if x[1]<1e-6),None),'open min',min(x[2] for x in q),flush=True)
 with open(out/'Hex alignment.csv','w')as f:
  w=csv.writer(f);w.writerow(['Phase error deg','At full depth mm','At proposed 2.1 mm setback mm']);w.writerows(q)
 print('done')
if __name__=='__main__':run()
