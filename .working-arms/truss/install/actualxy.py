from scan import *
import csv
xitems=[i for i,(j,r,chain,b) in scene.items()if i>735 and len(chain)>3 and chain[3]=='X Axis:1 <1>']
fixedx=[i for i in xitems if bboxgap(bounds(fixed[i][0]),np.array([-222.,180,-185,-168.,200.,-140]))<.1 and bounds(fixed[i][0])[3]-bounds(fixed[i][0])[0]<100]
idhead=[j for j in fixed if classify(j)=='head' and j!=646]+fixedx
xa=wrap(combined(fixed[i] for i in xitems if i not in fixedx))
head=wrap(combined(fixed[i] for i in idhead))
p=wrap(combined(lift[:16]))
xx=np.linspace(-125,125,11);yy=xx+155.8-153.251
rows=[]
for t,d,h in [(0,0,65),(15,330,0),(15,330,65),(30,0,0),(30,90,0),(30,180,0),(30,270,0),(30,330,0),(30,330,58),(30,210,58)]:
 r,b,dz=pose(t,d,h)
 setz(p,0,b,r)
 beamHits=[];headHits=[];minbeam=999;minhead=999
 for y in yy:
  setz(xa,0,np.array([0,y,0]))
  at=hit(xa,p)
  if at:beamHits.append(y)
  for x in xx:
   setz(head,0,np.array([x,y,0]))
   hh=hit(head,p)
   if hh:headHits.append((x,y))
   rows.append((t,d,h,round(x+125,2),round(y+153.251-30.8,2),int(at),int(hh)))
 print(t,d,h,len(beamHits)*11,'beam',len(headHits),'head',headHits[:1],flush=True)
with open('xy_test.csv','w') as f:
 out=csv.writer(f);out.writerow(['Tilt_deg','Heading_deg','Lift_mm','Nominal_X_mm','Nominal_Y_mm','Bridge_intersection','Toolhead_intersection']);out.writerows(rows)
