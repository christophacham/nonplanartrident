import csv,os,numpy as np,math
from pathlib import Path
import inverted as ik
a=Path(os.environ['AR'])/'Analysis'
body=list(csv.DictReader((a/'bodies.csv').open()))
cen=np.array([-195.,155.8,-358.])
M=lambda m:sum(float(r['grams']) for r in body if r['mode']==m)/1e3
mass=sum(map(M,['bed','block','eye']))
print('Mass',[(m,M(m))for m in ('bed','block','eye','z')],mass,M('z')+mass)
groups={}
for r in body:
 if r['mode']=='z':continue
 key=(r['mode'],int(r['station']) if r['mode']!='bed' else -1)
 groups[key]=groups.get(key,np.zeros(4))+float(r['grams'])*.001*np.r_[np.array([float(r[i])for i in 'xyz'])-cen,1]
cases={'Bare':(0,0,0,0),'Small 25%':(.394,0,0,40),'Small near rear':(.394,62.5,75,40),'Full box 25%':(4.38763,0,0,100),'Solid bound':(15.875,0,0,100),'1kg front corner':(1,-92,-92,95)}
def skew(x):return np.cross(np.eye(3),x)
def pose(b,t,h):
 c=185-b; R,O,z,s,roll,sw=ik.calc(t,h,0,120,b,c)
 drift=np.array([0.,b-85,0]);off=R@cen+O-cen+drift-R@drift
 u=ik.geometry(120,b,c)[2];fixed=ik.geometry()[1]-cen
 pins=fixed+np.outer(z,ik.Z);axis=u@R.T
 err=np.linalg.norm((fixed+s[:,None]*u)@R.T+off-pins,axis=1).max()
 surface=R@np.array([0,0,79.6])+off
 corners=np.array([[x,y,79.6]for x in (-127,127)for y in (-127,127)])@R.T+off
 high=min(90-z.max(),186-corners[:,2].max());low=-110-z.min()
 psi=math.degrees(math.atan2(R[1,0]-R[0,1],R[0,0]+R[1,1]))
 margin=min(*(s+[37.5,37.5,48]),*([25.5,25.5,15]-s))
 m=np.array([z.min(),z.max(),np.linalg.norm(surface[:2]),surface[2]-79.6,abs(psi),max(abs(sw)),max(abs(roll)),low,high,margin,err])
 return m,R,off,pins,axis,u,fixed
def loads(t,h):
 _,R,O,pts,axis,u,fixed=pose(120/3**.5,t,h)
 A=np.zeros((9,9)); first=np.zeros(3);T=np.zeros(3)
 for j in range(3):
    A[:3,j*3:j*3+3]=np.eye(3); A[3:6,j*3:j*3+3]=skew(pts[j]);A[6+j,j*3:j*3+3]=axis[j]
    for kind in ['eye','block']:
        g=groups[kind,j]
        if kind=='block':Q=R
        else:
            y=np.cross(ik.Z,u[j]);x=axis[j];v=y-x*(x@y);v/=np.linalg.norm(v)
            Q=np.array([x,v,np.cross(x,v)]).T@np.array([u[j],y,ik.Z])
        first+=Q@(g[:3]-g[3]*fixed[j])+g[3]*pts[j]
        T[j]=g[3]*axis[j,2]*9.80665
 g=groups['bed',-1];first+=R@g[:3]+O*g[3]
 rhs=[]
 for pay,x,y,z in cases.values():
    P=R@np.array([x,y,79.6+z])+O
    rhs.append(np.r_[9.80665*(mass+pay)*ik.Z,9.80665*np.cross(first+P*pay,ik.Z),T])
 r=np.linalg.solve(A,np.array(rhs).T).T.reshape(-1,3,3)
 return r
labels='angle minZ maxZ maxXYshift minCentreZchange maxCentreZchange maxYaw maxSwivel maxRoll allHeadingMinLift allHeadingMaxLift minStopGap closureError'.split()
with (a/'Travel comparison.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['Design']+labels)
 for tag,b in [('Side clamp',85),('Y120',120/3**.5)]:
    for t in [0,5,10,15,20,25,30]:
        arr=np.array([pose(b,t,h)[0]for h in range(360)])
        lo,hi=arr.min(0),arr.max(0)
        row=[tag,t,*np.round([lo[0],hi[1],hi[2],lo[3],hi[3],hi[4],hi[5],hi[6],hi[7],lo[8],lo[9],hi[10]],6)]
        w.writerow(row)
        if t in (10,20,30):print(tag,t, np.array(row[2:]).round(3))
with (a/'Reactions.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['Case','Tilt','Max front N','Max rear N','Min vertical N','Max vertical N','Min rear vertical N','Max rear vertical N','Peak moment upper estimate Nm'])
 for t in [0,10,15,20,25,30]:
    arr=np.array([loads(t,h)for h in range(360)])
    for j,n in enumerate(cases):
        r=arr[:,j];val=np.linalg.norm(r,axis=2);z=r[:,:,2];row=np.round([val[:,:2].max(),val[:,2].max(),z.min(),z.max(),z[:,2].min(),z[:,2].max(),val.max()*.0425],4);w.writerow([n,t,*row])
        if t in (0,20,30):print(n,t,row)
