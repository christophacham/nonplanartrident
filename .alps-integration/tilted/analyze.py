from analysis import *
import csv
from pathlib import Path
from scipy.interpolate import RegularGridInterpolator as RGI
import numpy as np
def calc(name,t):
 path=Path(name);w=path/str(t)
 a=np.load(path/'mesh.npz')
 f=a['fluid'];x,y,z=map(mid,[a[k] for k in 'xyz'])
 loc=np.argwhere(f);vz=z[loc[:,2]]
 U=read((w/'U').read_bytes());p=read((w/'p').read_bytes())*1.20
 phi=(w/'phi').read_bytes();q=read(phi);ex=read(phi,b'outlet').sum()*60000
 ob=np.load(path/'index.npz')
 A,B=ob['left'],ob['right'];k=a['k0']
 cross=(loc[A,2]==k-1)&(loc[B,2]==k)
 L=-q[cross&(x[loc[A,0]]<0)].sum()*60000;R=-q[cross&(x[loc[A,0]]>0)].sum()*60000
 uv=np.zeros(f.shape+(3,),np.float32)
 uv[f]=U
 ui=RGI((x,y,z),uv,bounds_error=False,fill_value=0)
 r=np.sqrt(np.linspace(4,16,81));theta=np.linspace(-np.pi/8,np.pi/8*15,480,endpoint=False)+np.pi/480
 ax=r[:,None]*np.cos(theta);ay=r[:,None]*np.sin(theta)
 # Measure in the plane at 0.55 mm normal distance from the tilted sheet
 angle=np.deg2rad(float(a['tilt']))
 dx=ax*np.cos(angle)-.55*np.sin(angle)
 dz=ax*np.sin(angle)+.55*np.cos(angle)-.20
 zeta=(dz-26*np.tan(angle)*dx/26.2)/(1-np.tan(angle)*dx/26.2)
 speeds=np.linalg.norm(ui((dx,ay,zeta)),axis=2)
 l=speeds.reshape(len(r),8,-1).mean((0,2))
 # flux-weighted total pressure on a horizontal plane 3 mm below the socket.
 up=p+.6*(U**2).sum(1)
 plane=(vz[A]<94.58)&(vz[B]>=94.58)
 dp=np.sum((up[A[plane]]+up[B[plane]])*.5*q[plane])/q[plane].sum()
 return dict(name=name,iteration=t,cells=len(p),net=ex,left=L,right=R,Ptotal=dp,mean=l.mean(),weakest=l.min(),**dict(zip(['E','NE','Rear','NW','W','SW','Front','SE'],l))),ui
def report(names):
 rows=[]
 for n in names:
  for t in sorted(int(k.name) for k in Path(n).glob('[1-9]*') if (k/'phi').exists()):
   j,u=calc(n,t);rows.append(j)
   print(n,t,'Q %.3f L %.2f R %.2f dP %.1f mean %.3f min %.3f F %.3f R %.3f'%(j['net'],j['left'],j['right'],j['Ptotal'],j['mean'],j['weakest'],j['Front'],j['Rear']))
 return rows
if __name__=='__main__':report(sys.argv[1:])
