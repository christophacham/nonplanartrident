from geom import *
import inverted as ik
from scipy.spatial import ConvexHull
from collections import Counter
data=json.load(open(H/'star120.json'))
static=json.load(open(H/'sim120/static.json'))+json.load(open('installed.json'))
static=[r for r in static if classify(r)!='belt']
for r in static:r[4]=classify(r)
def mgr():
 return tr.collision.CollisionManager()
fixed,beam,head,moving=[mgr()for k in range(4)]
verts={}
for i,r in enumerate(static):
 n,p,f,c,m,k=r
 g=mesh(r)
 key=str(k)+' '+n
 if m=='head':verts[key]=np.asarray(g.vertices)
 {'head':head,'beam':beam}.get(m,fixed).add_object(key,g)
by={}
for i,r in enumerate(data):
 n,_,_,c,m,k=r;key=str(i)+' '+n
 moving.add_object(key,mesh(r))
 by[key]=m+str(k) if m in ('z','block','eye') else 'bed'
B=120/3**.5;C=185-B;O=np.array([0.,0.,-47]);cen,eyes,u=ik.geometry(120,B,C);pins=eyes-cen+O;v=np.cross(ik.Z,u)
def trn(x,y,z=0):
 M=np.eye(4);M[:3,3]=[x,y,z];return M
def pose(a,h,l,x,y):
 R,T,dz,slide,roll,art=ik.calc(a,h,l,120,B,C)
 M=np.eye(4);M[:3,:3]=R;M[:3,3]=O-R@O+T+R@cen-cen
 mats={'bed':M}
 for i in range(3):
    X=R@u[i];Y=v[i]-X*(X@v[i]);Y/=np.linalg.norm(Y)
    Q=np.array([X,Y,np.cross(X,Y)]).T@np.array([u[i],v[i],ik.Z])
    for t,r in [('z',np.eye(3)),('eye',Q),('block',R)]:
        m=np.eye(4);m[:3,:3]=r;m[:3,3]=pins[i]+dz[i]*ik.Z-r@pins[i];mats[t+str(i)]=m
 for n,tag in by.items():moving.set_transform(n,mats[tag])
 for g,dx in [(head,x),(beam,0)]:
  t=trn(dx,y)
  for n in g._objs:g.set_transform(n,t)
 return M,dz,slide,roll,art
def collisions(a,b):
 return set(a.in_collision_other(b,return_names=True)[1])
pose(0,0,0,0,0)
baseline=[collisions(moving,fixed),collisions(head,beam),collisions(beam,fixed),collisions(head,fixed)]
for j,c in enumerate(baseline):print('reference',j,len(c),sorted(c)[:30])
sample=[np.unique(g.round(5),axis=0) for n,g in verts.items() if '4010 duct' in n or '31_55' in n]
noz=verts['0 31_55'];tip=noz[noz[:,2]<noz[:,2].min()+.001];print('nozzle flat',tip.min(0),tip.max(0))
sh=de(data[134][1],'f');assert 'Spring sheet' in data[134][0];print('sheet',sh.min(0),sh.max(0))
def test(a,h,l,x,y):
 M,d,s,rr,aa=pose(a,h,l,x,y)
 N=M[:3,2];pt=M[:3,3]+N*sh[:,2].max()
 gap=(park+[x,y,-.6398]-pt)@N/N[2]
 local=M[:3,:3].T@(park+[x,y,-gap-.6398]-M[:3,3])
 on=abs(local[0])<=127 and -111.282<=local[1]<=142.718
 railGap=min(np.min(s+[37.5,37.5,48]),np.min([25.5,25.5,15]-s))
 pairs=[collisions(moving,fixed)-baseline[0],collisions(head,beam)-baseline[1],collisions(beam,fixed)-baseline[2],collisions(head,fixed)-baseline[3],collisions(moving,head),collisions(moving,beam)]
 contacts=[' | '.join(a+' vs '+b for a,b in sorted(c))for c in pairs]
 return [a,h,l,x,y,*np.round(np.r_[d,s,rr,aa,railGap,gap,local[:2]],4),on,*contacts]
def record(title,poses):
 ct=Counter()
 with open('out/'+title+'.csv','w')as f:
  w=csv.writer(f);w.writerow(['Tilt deg','Downhill deg','Centre lift mm','Head dX mm','Bridge dY mm']+[part+' '+side for part in ['dZ mm','Rail mm','Roll deg','Eye residual deg']for side in ['FL','FR','Rear']]+['Stop margin mm','Tip centre above plane mm','Hit X local mm','Hit Y local mm','Within square','Bed vs fixed new','Head vs beam new','Beam vs fixed new','Head vs fixed new','Bed vs head','Bed vs beam'])
  for p in poses:
   r=test(*p);w.writerow(r)
   for j,c in enumerate(r[-6:]):
    if c:ct[j]+=1
  print(title,ct)
record('01 Orbit at 20 deg',[(20,h,0,round(90*math.cos(math.radians(h)),3),round(90*math.sin(math.radians(h)),3))for h in range(361)])
record('02 Level XY grid',[(0,0,0,x,y)for x in range(-125,126,10)for y in list(range(-120,121,10))+[125]])
record('03 Level lift',[(0,0,z,0,0)for z in range(-110,91)])
record('04 High side sweep',[(20,h,l,round(-95*math.cos(math.radians(h)),3),round(-95*math.sin(math.radians(h)),3))for h in range(0,360,2) for l in (0,20,35,39)])
record('05 Fixed head sweep',[(20,h,0,0,0)for h in range(360)])
for j,ref in enumerate(baseline):print(j,len(ref))
def singlemotor(i,d):
 normal=np.linalg.solve(np.c_[pins[:,:2],np.ones(3)],np.eye(3)[i]*d)
 a=math.degrees(math.atan(np.linalg.norm(normal[:2])))
 h=math.degrees(math.atan2(-normal[1],-normal[0]))%360
 assert np.max(abs(ik.calc(a,h,normal[2],120,B,C)[2]-np.eye(3)[i]*d))<.0001
 return a,h,normal[2],0,0
record('06 Single drives',[singlemotor(i,d) for i in range(3) for d in range(-66,67,2)])
pts=[(10,0,15,0,0),(20,5,0,0,0)]
for j in range(180):
 a=20*(.5-.5*math.cos(math.radians(2*j)));h=2*j;l=24*math.sin(math.radians(h))
 pts.append((a,h,l,80*math.cos(math.radians(h)),80*math.sin(math.radians(h))))
record('07 Combined',pts)
def near():
 for h in range(360):
  d=math.radians(h);x=-84*math.cos(d);y=-84*math.sin(d);M,_,_,_,_=pose(20,h,0,x,y);N=M[:3,2]
  nom=(park+[x,y,-.6398]-M[:3,3]-N*sh[:,2].max())@N/N[2]
  for gap in [.2,.4,1.0]:
   if nom-gap+max(ik.calc(20,h,0,120,B,C)[2])<=90:yield 20,h,nom-gap,x,y
record('08 Near nozzle',near())
