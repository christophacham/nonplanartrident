from model import *
import csv
f,m,d=bodies()
A=tm.util.concatenate(list(meshgroup(f).values()))
B=tm.util.concatenate(list(meshgroup(m).values()))
L=mesh(m[1][1]);BB=tm.util.concatenate([a for k,a in meshgroup(m).items()if k!='contact screw'])
C=mesh(shoe())
# Retain the full slider in narrow-phase tests. Exclude only the designated drive patch for measuring other clearances.
patched=carriage().cut(box((14,21,86),(22,55,120)))
hulls=[mesh(patched)]+[mesh(g)for n,g,c in m[2:]]
other=tm.util.concatenate(hulls)
cp=S.cm({k:head[k] for k in ('sideL','bridge')})
nc=S.cm({k:v for k,v in head.items()if k not in ('sideL','bridge')})
print('frame',mount.min_distance_single(A,return_name=True))
def check(name,seq,file):
 rows=[]
 for h,x,y,z in seq:
  rot=T(delta)@S.rot(z)@T(-delta)
  for cm in (client,nc):cm.set_transform('H50',rot)
  P=T([-x,-y,0]);Q=P@T(slide(h))
  a,ka=client.min_distance_single(A,transform=P,return_name=True)
  b,kb=min([client.min_distance_single(other,transform=Q,return_name=True),nc.min_distance_single(C,transform=Q,return_name=True)])
  r,kr=client.min_distance_single(L,transform=Q,return_name=True)
  c,kc=cp.min_distance_single(C,transform=Q,return_name=True)
  hh=client.in_collision_single(BB,transform=Q,return_names=True)
  rows.append([h,x,y,z,a,ka,b,kb,r,kr,c,kc,' '.join(sorted(hh[1]))])
 print(name,'total',len(rows),'minima')
 for j in (4,6,8,10):print(j,min(rows,key=lambda v:v[j]))
 print('conflicts',sum(bool(r[-1]) for r in rows),'max contact gap',max([r[10]for r in rows if r[1]<=11] or [0]),flush=True)
 with open(here/(file+'.csv'),'w')as stream:
  s=csv.writer(stream);s.writerow(('Lift','X','Y','Angle','Fixed clearance','Fixed neighbour','Slide clearance without drive contact','Slide neighbour','Screw clearance','Screw neighbour','Drive face gap','Drive surface','Overlap'));s.writerows(rows)
ph=np.loadtxt(out.parent/'Crossbow C unified'/'Contact.csv',delimiter=',',skiprows=1,usecols=(1,2))
# New Y datum. Re-solve the nominal lever contact at each angle.
def recalc(k):
 rot=T(delta)@S.rot(k)@T(-delta)
 arm.set_transform('lever',rot)
 lo=0;hi=14
 for it in range(18):
  y=(lo+hi)/2
  if arm.in_collision_single(L,transform=T([0,-y,0])):hi=y
  else:lo=y
 return lo
# Same major-diameter cylinder where it contacts the lever. Verify with bisection.
for row in ph:row[1]=recalc(row[0])
print('contact',ph[0],ph[-1],flush=True)
check('engage' ,[(min(i,11),i,0,0) for i in np.arange(21,-.01,-.25)],'engage')
check('press',[(0,0,y,z)for z,y in [(0,.25),(0,.75)]+list(ph)],'press')
check('side',[(11,x,y,0)for x in [-.5,0,3,6,9,11,14,15,16] for y in ([10,16,18,21,24] if x<15 else [-.15,1,5,10,15,20])],'edge')
