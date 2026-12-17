import numpy as np
from pathlib import Path
import re,sys
from scipy.interpolate import RegularGridInterpolator as RGI
def read(a,tag=b'internalField'):
 m=re.search(tag+rb'\b.*?List<(vector|scalar)>\s+(\d+)\s*\(',a,re.S)
 n=int(m[2]); k=3 if m[1]==b'vector' else 1
 return np.frombuffer(a,dtype='<f8',count=n*k,offset=m.end()).reshape((n,k)).squeeze()
def mid(a):return (a[:-1]+a[1:])*.5
class Case:
 def __init__(self,name,t=None):
  self.name=name
  path=Path(name)
  data=np.load(path/'mesh.npz')
  for k in data: setattr(self,k,data[k])
  self.axes=tuple(map(mid,(self.x,self.y,self.z)))
  self.cx,self.cy,self.cz=self.axes
  if t is None: t=max(int(f.name) for f in path.glob('[1-9]*') if (f/'phi').exists())
  self.t=t
  p=path/str(t)
  self.u=np.zeros(self.fluid.shape+(3,))
  self.u[self.fluid]=read((p/'U').read_bytes())
  self.uinterp=RGI(self.axes,self.u,bounds_error=False,fill_value=0)
  phi=(p/'phi').read_bytes()
  inlet=read(phi,b'inlet');outlet=read(phi,b'outlet')
  xx,yy=np.meshgrid(self.cx,self.cy,indexing='ij')
  xi=xx[self.mouth&self.fluid[:,:,-1]]
  self.q=-np.array([inlet[xi*s>0].sum() for s in [-1,1]])*6e4
  self.error=(inlet.sum()+outlet.sum())/inlet.sum()
  self.ang=np.deg2rad(float(self.tilt))
 def loc(self,x,y,z):
  h=np.clip(x*np.tan(self.ang)+y*np.tan(np.radians(self.pitch)),-6.,6.)
  z=np.where(z<11.5,11.5-(11.5-z)/(1-h/(11.5-self.z[0])),z)
  return tuple(np.broadcast_arrays(x,y,z))
 def vel(self,x,y,z):return self.uinterp(self.loc(x,y,z))
 def layer(self,x,y,h=.55):
  return self.vel(x*np.cos(self.ang),y,self.z[0]+x*np.sin(self.ang)+h)
 def ring(self,h=.55,rs=(2,4),n=8):
  r=np.sqrt(np.linspace(rs[0]**2,rs[1]**2,81));a=np.linspace(-np.pi/n,np.pi/n* (2*n-1),n*60,endpoint=False)+np.pi/n/60
  x=r[:,None]*np.cos(a);y=r[:,None]*np.sin(a)
  u=self.layer(x,y,h)
  M=np.linalg.norm(u,axis=-1)
  return M.reshape(len(r),n,-1).mean((0,2))
 def report(self):
  l=self.ring()
  print('%s %3d L/R %4.1f %4.1f L/min, err%% %.3g, Umax %.2f, ring %.2f, sectors R RR B BL L LF F FR'%(self.name,self.t,*self.q,100*self.error,np.linalg.norm(self.u,axis=-1).max(),l.mean()),np.round(l,2))
if __name__=='__main__':
 for name in sys.argv[1:]:
  if name.startswith('-'):
   for t in sorted(int(f.name) for f in Path(name[1:]).glob('[1-9]*') if (f/'phi').exists()): Case(name[1:],t).report()
  else: Case(name).report()
