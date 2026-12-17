import os,sys
from pathlib import Path
import cadquery as cq, numpy as np, json,csv
d=Path(os.environ['OUT'])/'CAD'
s=cq.Compound.makeCompound(cq.importers.importStep(str(d/'V37 Hybrid V2 installed.step')).vals())
solids=s.Solids()
print('Solid count',len(solids),'valid',s.isValid(),flush=True)
new,_=json.loads(Path('geometry.json').read_text())
def box(g):
 b=g.BoundingBox()
 return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
b=np.array([box(g) for g in solids])
ids=[]
with (d/'V37 placement check.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['V2 body','STEP position','Center delta mm','Size delta mm'])
 for st,kind,name,c,p,e in new:
  dp=np.linalg.norm(b.mean(1)-np.array(p)-[0,0,65],axis=1)
  de=np.linalg.norm(b[:,1]-b[:,0]-e,axis=1)
  i=np.argmin(dp+de)
  ids.append(i)
  if dp[i]+de[i]>.02:print('check',name,i,dp[i],de[i],flush=True)
  w.writerow([name,i+1,round(dp[i],5),round(de[i],5)])
print('Matched',len(set(ids)),flush=True)
hits=[]
for j in ids:
 test=np.where(((b[:,0]<b[j,1]-.001)&(b[:,1]>b[j,0]+.001)).all(axis=1))[0]
 for i in test:
  if i in ids:continue
  v=sum(g.Volume() for g in solids[i].intersect(solids[j]).Solids())
  if v>.001:hits.append([int(i+1),int(j+1),float(v),new[ids.index(j)][2],b[i].mean(0).round(2).tolist()])
print('positive volume between added and retained',hits,flush=True)
print('invalid solids', [i+1 for i,g in enumerate(solids) if not g.isValid()])
