from reach import *
from math import *
controls=np.array([[0,0,0],[8,0,0],[26,12,-3],[48,23,-4],[61,19,0],[98,-25,5],[117,-24,1],[152,22,-5],[171,18,-3],[192,0,0]])
def section(s):
 j=np.clip(np.searchsorted(controls[:,0],s,side='right'),1,len(controls)-1)
 a,b=controls[j-1:j+1]
 tx,ty=(a+(b-a)*(.5-.5*cos(pi*(s-a[0])/(b[0]-a[0]))))[1:]
 tilt=hypot(tx,ty);heading=degrees(atan2(-ty,-tx))%360 if tilt>1e-9 else 0
 R,o,dz,sl=pose(tilt,heading)
 speed=R[2]+1.10*(R[2,0]*R[0]+R[2,1]*R[1])
 return tilt,heading,R,o,dz,sl,speed
def setup():
 S=np.linspace(0,192,1921)
 V=np.array([section(s)[-1] for s in S])
 centers=np.vstack((np.zeros(3),np.cumsum((V[:-1]+V[1:])*.05,axis=0)))
 centers[:,:2]-=(centers[:,:2].max(0)+centers[:,:2].min(0))*.5
 print('center ranges',centers.min(0),centers.max(0))
 return centers
def rim(s,a,centers):
 tilt,heading,R,o,dz,sl,speed=section(s)
 radius=9+4*.5*(1+cos(pi*min(s/10,1)))+1.5*.5*(1+cos(pi*min((192-s)/6,1)))
 local=centers[round(s*10)]+radius*(R[0]*cos(a)+R[1]*sin(a))+[0,0,46.0]
 world=R@(C+local)+o
 lift=(-204.809-.64)-world[2]
 x,y=world[:2]-[-195,153.251]
 return local,world,tilt,heading,lift,x,y,dz,sl
if __name__=='__main__':
 centers=setup()
 print('centers',centers[::160].round(1),flush=True)
 quick=[]
 fails={}
 for i in range(1921):
  s=i*.1;a=2*pi*i/3
  local,w,t,d,up,x,y,dz,sl= rim(s,a,centers)
  if i%2==0:
   for h in hits(t,d,up,(x,y)):fails.setdefault(h,[]).append((s,round(d,1),round(t,1)))
  quick.append([t,d,up,x,y,*(dz+up),*sl])
 print('ranges',np.min(quick,axis=0).round(2),np.max(quick,axis=0).round(2))
 for h,v in fails.items():print(h,len(v),v[0],v[-1])
