from model import *
import csv
f,m,d=bodies()
A=tm.util.concatenate(list(meshgroup(f).values()))
B=tm.util.concatenate(list(meshgroup(m).values()))
C=mesh(d[0][1])
L=mesh(m[1][1]);BB=tm.util.concatenate([a for k,a in meshgroup(m).items()if k!='contact pin'])
parts=S.cm(meshgroup(f))
hold=S.cm({'striker':C})
print('face rest',client.min_distance_single(C,return_name=True),client.in_collision_single(C,return_names=True))
for k,mi in {**meshgroup(f),**meshgroup(m)}.items():
 print('precheck',k,'0',client.min_distance_single(mi,return_name=True),'13',client.min_distance_single(mi,transform=T(slide(13)) if k in meshgroup(m) else None,return_name=True),'pad',hold.min_distance_single(mi))
print('frame',mount.min_distance_single(C,return_name=True),mount.min_distance_single(A,return_name=True))
def check(name,seq,file):
 rows=[]
 for (h,x,y,z) in seq:
  rot=T(delta)@S.rot(z)@T(-delta)
  client.set_transform('H50',rot)
  P=T([-x,-y,0]);Q=P@T(slide(h))
  a,ka=client.min_distance_single(A,transform=P,return_name=True)
  b,kb=client.min_distance_single(BB,transform=Q,return_name=True)
  r,kr=client.min_distance_single(L,transform=Q,return_name=True)
  c=hold.min_distance_single(A,transform=P)
  hh=hold.in_collision_single(B,transform=Q)
  rows.append([h,x,y,z,a,ka,b,kb,r,kr,c,hh])
 print(name,'total',len(rows),'minima')
 for k in [4,6,8,10]:
  print(k,min(rows,key=lambda v:v[k]))
 print('pad conflict',sum(r[-1] for r in rows))
 with open(here/(file+'.csv'),'w')as stream:
  s=csv.writer(stream);s.writerow(('Lift','X','Y','Angle','Fixed clearance','Fixed neighbour','Slide clearance','Slide neighbour','Pin clearance','Pin neighbour','Pad to fixed','Pad mesh contact'));s.writerows(rows)
ph=np.loadtxt(out.parent/'Crossbow C unified'/'Contact.csv',delimiter=',',skiprows=1,usecols=(1,2))
check('engage',[(min(i,13),i,0,0) for i in np.arange(21,-.01,-.25)],'engage')
check('press',[(0,0,y,z)for z,y in [(0,.5),(0,1)]+list(ph)],'press')
check('parked',[(13,x,y,0)for x in [-.5,0,3,6,9,13,16,18,20] for y in ([21,25,30] if x<18 else [-.15,1,5,10,15,20])],'edge')
