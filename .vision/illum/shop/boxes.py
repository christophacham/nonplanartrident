import csv,numpy as np,cadquery as cq
from pathlib import Path
out=Path('../outputs/R2 250/Lighting layout study')
a=cq.Assembly(name='Compact lighting - 36-9284 space only')
rows=list(csv.reader(open('illum/clipstudy/Compact placements.csv')))[1:6];coords=[]
for r in rows:
 p=np.array(r[5:8],float);n=np.array(r[8:11],float);n/=np.linalg.norm(n)
 axis=np.array(r[15:18],float)-np.array(r[12:15],float); axis/=np.linalg.norm(axis)
 l=int(r[2]);w,h=18.,8.5
 g=cq.Workplane(cq.Plane(origin=tuple(p-n*h/2),xDir=tuple(axis),normal=tuple(n))).box(l+10,w,h).val()
 a.add(g,name=r[1]+' - clearance only',color=cq.Color(*((1,.61,.12) if l>200 else (.04,.73,.66))))
 coords.append((r[1],l,l+10,l//50,w,h,r[11],*p,*np.round(n,6)))
f=out/'Clas Ohlson 36-9284 - clearance only.step'
a.export(str(f));sh=cq.importers.importStep(str(f)).solids().vals()
assert len(sh)==5 and all(g.isValid() for g in sh)
for i,g in enumerate(sh):
 assert abs(g.Volume()-coords[i][2]*18*8.5)<.01
 assert all(g.intersect(o).Volume()<1e-5 for o in sh[:i])
assert sum(r[1]for r in coords)==1250 and sum(r[2]for r in coords)==1300
with open(out/'Five light cuts.csv','w')as fp:
 w=csv.writer(fp);w.writerow(['Station','LED mm','Channel and diffuser proposed mm','50 mm intervals','Body width mm','Depth mm','Angle down deg','Diffuser centre X','Y','Z','Normal X','Normal Y','Normal Z']);w.writerows(coords)
print('five valid envelopes, no mutual intersection, 1250 mm tape and 1300 mm profiles')
