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
loaded={}
for n,g,m,k in meshes('star120.json'):
 tag=(m+str(k)) if m in ('z','eye','block')else 'bed'
 loaded.setdefault(tag,[]).append(g)
moving={tag:tr.util.concatenate(v) for tag,v in loaded.items()}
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
 hits=[]
 for t,g in moving.items():
    hit,items=fixed.in_collision_single(g,mats[t],return_names=True)
    if hit:hits+=sorted(t+' / '+i for i in items)
 return [a,h,l,*dz.round(3),round(cl,3),' | '.join(hits)]
print('ready',flush=True)
for arg in [(0,0,0),(0,0,65),(20,5,0),(30,0,0),(30,90,0),(0,0,-75)]:print(test(*arg),flush=True)
