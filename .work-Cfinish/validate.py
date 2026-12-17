from prod import *
from checks import *
from prod import *
from sweep import tmotion as oldmove
def tmotion(i,t,h):
 if t=='rocker':return rotate(px,pz,rockerAngle(h))
 if t=='driver':return rotate(shaftX,107,driverAngle(h)-driverAngle(0))
 return np.eye(4)
import csv
p=poseC(0)
data=[('fixed' if j<16 else 'rocker' if j<20 else 'driver',n,mesh(g)) for j,(n,g,c) in enumerate(p)]
r=S.cm({n:g for t,n,g in data if t=='fixed'})
import checks
checks.tmotion=tmotion
parkcheck(2,data)
static=poseC(0)[0][1]
a=arm_pair()[0][1]
print('Stop at 0',static.distance(a),'clear at 0.2 up',static.distance(turn(a,px,pz,angPin(px,pz,.2))))
for g,h in [(static,91.65),(a,91.65)]:
 print('face',[(round(f.Area(),3),bounds(f)) for f in g.Faces() if f.geomType()=='PLANE' and abs(bounds(f)[2]-h)<.0001 and abs(bounds(f)[5]-h)<.0001])
w,L=tucked()
cab=mesh(w).apply_translation(-offset)
print('wire',L)
results=[]
for j,(t,n,m) in enumerate(data):
 trial=[]
 for h in ([0] if t=='fixed' else np.linspace(0,13,53)):
  tr=tmotion(2,t,h)
  d,k=client.min_distance_single(m,transform=tr,return_name=True)
  f,obs=mount.min_distance_single(m,transform=tr,return_name=True)
  e,station=beam.min_distance_single(m,transform=tr,return_name=True)
  trial.append((float(d),k,float(f),obs,float(e),station,h))
  if t!='fixed':
   hit,who=r.in_collision_single(m,transform=tr,return_names=True)
   if hit and h>0:print('contact',h,n,who)
 results.append(trial)
 print('clear',n,'head',min(trial)[:2],'frame',min(trial,key=lambda v:v[2])[2:4])
print('min head',min(sum(results,[])),'gantry',min(sum(results,[]),key=lambda v:v[4]))
with open(project/'Deployment.csv','w')as f:
 wr=csv.writer(f);wr.writerow(['Role','Lift from stop (mm)','Nearest reference','Gap (mm)'])
 for j in range(16,24):
  for q in results[j]:wr.writerow([data[j][1],round(q[-1],3),q[1],round(q[0],4)])
rows=levercheck(2,data)
with open(project/'Contact.csv','w')as f:
 w=csv.writer(f);w.writerow(['Station','Lever (deg)','Rearward (mm)','Other body clearance (mm)','Head part','Dock part']);w.writerows(rows)
