from trilift import *
ar=Path(os.environ['AR'])/'Analysis'
g=cq.importers.importStep(str(ar/'rearTie.step')).val()
print('base',bb(g),g.Volume())
rib=cq.Workplane('XZ',origin=(0,11.5,0)).polyline([(-88,-14),(-88,-21),(-82,-25),(-54,-25),(-22,-18),(-22,-14)]).close().extrude(18).edges('|Y and <Z').fillet(5).val()
rib=cq.Workplane(obj=rib).edges('|Z').fillet(2.2).val()
# Only the added material needs a new motion check.
w=turn(rib,-90).translate(tuple(eyes[2]-origin120))
verts,fs=w.tessellate(.02,.10)
vv=np.array([a.toTuple()for a in verts])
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
probe=tr.Trimesh(vv,fs,process=False)
out=Path(os.environ['AR'])
with (out/'Analysis/Short rib travel.csv').open('w')as f:
 writer=csv.writer(f);writer.writerow(['Tilt','Heading','Rear Z','Contacts'])
 for a in range(31):
  for h in range(360 if a else 1):
    mats,dz,cl=pose(a,h,0)
    for name,key in by.items():moving.set_transform(name,mats[key])
    flag,names=moving.in_collision_single(probe,mats['z2'],return_names=True)
    names=[z for z in names if not z.startswith('176 ')]
    writer.writerow([a,h,dz[2],','.join(names)])
    if names:print(a,h,names)
print('Rib frame check')
for l in np.arange(-110,90.01,0.25):
 T=np.eye(4);T[2,3]=l
 flag,names=fixed.in_collision_single(probe,T,return_names=True)
 if names:print('chassis',l,names)
print('complete')
