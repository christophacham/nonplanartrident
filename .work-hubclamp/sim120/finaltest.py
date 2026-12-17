import numpy as np,json,base64,trimesh as tr,math,csv,os,sys
import inverted as ik
from pathlib import Path
p=Path('sim120')
def decode(a,d):return np.frombuffer(base64.b64decode(a),d).reshape(-1,3)
def meshes(path):
 for i,(n,vs,fs,c,m,k) in enumerate(json.load(open(path))):
    yield n,tr.Trimesh(decode(vs,'f'),decode(fs,'uint32'),process=False),m,k
fixed=tr.collision.CollisionManager()
for n,g,m,k in meshes(p/'static.json'):fixed.add_object(str(k)+' '+n,g)

moving=tr.collision.CollisionManager()
by={}
for i,(n,g,m,k) in enumerate(meshes('star120.json')):
 tag=(m+str(k)) if m in ('z','eye','block')else 'bed'
 name=str(i)+' '+n
 moving.add_object(name,g)
 by[name]=tag
B=120/3**.5;C=185-B;origin=np.array([0.,0.,-47]);cen,eyes,u=ik.geometry(120,B,C);pins=eyes-cen+origin;v=np.cross(ik.Z,u)
def pose(a,h,l):
 R,O,dz,slide,*_=ik.calc(a,h,l,120,B,C)
 M=np.eye(4);M[:3,:3]=R;M[:3,3]=origin-R@origin+O+R@cen-cen
 mats={'bed':M}
 for i in range(3):
    X=R@u[i];Y=v[i]-X*(X@v[i]);Y/=np.linalg.norm(Y)
    Q=np.array([X,Y,np.cross(X,Y)]).T@np.array([u[i],v[i],ik.Z])
    for t,r in [('z',np.eye(3)),('eye',Q),('block',R)]:
        m=np.eye(4);m[:3,:3]=r;m[:3,3]=pins[i]+dz[i]*ik.Z-r@pins[i];mats[t+str(i)]=m
 corners=np.array([[x,y,32.6]for x in (-127,127) for y in (28.8-140.0820323,282.8-140.0820323)])
 clearance=139-np.max((corners@R.T+M[:3,3])[:,2])
 return mats,dz,clearance
def test(a,h,l):
 mats,dz,cl=pose(a,h,l)

 for name,key in by.items():moving.set_transform(name,mats[key])
 hit,names=moving.in_collision_other(fixed,return_names=True)
 hits=[]
 for n,r in names:
    j=int(r.split()[0])
    if 'T8 flange' in n and j in (926,957,991):continue
    if 'MGN9H' in n and j in (864,889,902):continue
    hits.append(n+' vs '+r)
 return [a,h,l,*dz.round(3),round(cl,3),' | '.join(sorted(hits))]
def allowed(row):
 return min(row[3:6])>=-110.00001 and max(row[3:6])<=90.00001 and row[6]>=0
rows=set([(0,0,z)for z in range(-110,91,2)]+[(a,h,0)for a in range(1,31)for h in range(0,360,10)]+[(a,5,0)for a in range(0,21)]+[(a,h,z)for a in [10,20,30]for h in range(0,360,10)for z in (-90,-60,-30,30,60,90)]+[(20,h,0) for h in range(360)]+[(a,0,0)for a in range(31)])
expected=set(next(csv.reader(open("sim120/check.csv"))))
expected=set(list(csv.reader(open("sim120/check.csv")))[1][-1].split(" | "))
assert len(expected)==12
out=Path(os.environ['TR'])/'Installed motion';out.mkdir(exist_ok=True)
with open(out/'Chassis check.csv','w')as f:
 w=csv.writer(f);w.writerow(['Tilt deg','Downhill deg','Lift mm','Left Z mm','Right Z mm','Rear Z mm','Plate plane margin mm','Travel and plane check','Recurring guide contacts','Other mesh contacts'])
 for i,r in enumerate(sorted(rows)):
    q=test(*r)
    hits=set(q[-1].split(" | "));new=hits-expected
    w.writerow(q[:-1]+['inside' if allowed(q) else 'outside',len(expected&hits),' | '.join(sorted(new))])
    if i%200==0:print(i);f.flush()
