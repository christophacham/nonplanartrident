from asset import *
import fcl
from scipy.spatial.transform import Rotation
from math import *
def pose(t,d,h=0):
 u,v=cos(radians(d)),sin(radians(d));k=1-cos(radians(t));ss=sin(radians(t))
 xx=1-k*u*u;yy=1-k*v*v;xy=-k*u*v; a=205*85/120
 yaw=atan2((a-120)*xy,120*xx+a*yy)
 R=Rotation.from_rotvec([0,0,yaw]).as_matrix()@Rotation.from_rotvec([-radians(t)*v,radians(t)*u,0]).as_matrix()
 drift=np.array([-120*(cos(yaw)*xy-sin(yaw)*yy),85*(cos(yaw)*(yy-xx)+2*sin(yaw)*xy),0])
 center=np.array([-195.,155.8,-340.])
 b=center+drift+[0,0,h]-R@center
 return R,b,ss*np.array([120*u+85*v,-120*u+85*v,-120*v])+h
r0,d0,init=pose(15,330)
def combined(group):
 verts=[];tris=[];n=0
 for v,f in group:
  verts.append(v);tris.append(f+n);n+=len(v)
 return np.vstack(verts),np.vstack(tris).astype('i')
groups=[];lift=[]
for ix in range(109):
 v,f=combined([bone(k)for k in np.where(mp==ix)[0]])
 if ix<16:v=(v-d0)@r0
 else:v=v-[0,0,init[(ix-16)//31]]
 lift.append((v,f))
for k in range(3):groups.append(lift[16+31*k:47+31*k])
fixed={i:bone(i) for i in list(range(len(pieces)))+list(scene) if (i<len(mp) and mp[i]<0) or i>731}
def title(i):
 if i==173:return 'CPAP cable'
 if i==64:return 'CPAP hose'
 if i in [113,239]:return 'side duct'
 if i<len(mp):return classify(i)+' '+str(i)
 return label(i)[:50]
def wrap(vf):
 v,f=vf
 q=fcl.BVHModel();q.beginModel(len(f),len(v));q.addSubModel(np.ascontiguousarray(v,dtype=float),np.ascontiguousarray(f,dtype=np.int32));q.endModel()
 return fcl.CollisionObject(q)
def setz(a,h=0,b=None,r=None):
 if b is None:b=np.zeros(3)
 a.setTransform(fcl.Transform(np.eye(3) if r is None else np.ascontiguousarray(r),b+[0.,0.,h]))
def distance(a,b):
 return fcl.distance(a,b,fcl.DistanceRequest(),fcl.DistanceResult())
def hit(a,b):return fcl.collide(a,b,fcl.CollisionRequest(),fcl.CollisionResult())>0
def bboxgap(u,v):return np.linalg.norm(np.maximum(0,np.maximum(v[:3]-u[3:],u[:3]-v[3:])))
def hull(g):return bounds(np.vstack([v for v,f in g]))
def sweep():
 fb={i:bounds(q[0])for i,q in fixed.items()}
 for k,grp in enumerate(groups):
  for name,arr in [('holder',grp[:21]),('block',grp[21:30]),('nut',grp[30:])]:
   a=wrap(combined(arr));box=hull(arr)+[0,0,-110,0,0,90]
   for i,b in fb.items():
    if bboxgap(box,b)>12.:continue
    if name=='block' and i in (864,889,902):continue
    if name=='nut' and 'Leadscrew:' in title(i):continue
    z=wrap(fixed[i])
    def fn(h):
     setz(a,h)
     return distance(a,z)
    # Bound variation between samples by vertical translation. Subdivide near contact.
    vals={};stack=[(-110.,90.)]
    while stack:
     l,u=stack.pop();h=(l+u)/2;v=fn(h);vals[h]=v
     if v>(u-l)/2+.15:continue
     if u-l>.5:stack.extend([(l,h),(h,u)])
    for h in [-110.,0.,90.,init[k]]:vals[h]=fn(h)
    d,h=min((d,h)for h,d in vals.items())
    if d<11.5 or i in (173,64,113,239):
     coll=[x for x,v in vals.items()if v<=1.e-6]
     print(k,name,i,title(i),round(d,4),round(h,3),len(vals), 'at0',round(vals[0.],4),'at15',round(vals[init[k]],4),'HIT' if coll else 'ok',(min(coll),max(coll)) if coll else '',flush=True)
if __name__=='__main__':sweep()
