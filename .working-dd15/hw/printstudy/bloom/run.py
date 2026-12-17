import sys,os
from pathlib import Path
sys.path.append(str(Path('..').resolve()))
from reach import *
from math import *
def ease(x):
 return .5-.5*cos(pi*min(max(x,0),1))
def ramp(s,a,b):return ease((s-a)/(b-a))
def lerp(keys,s):
 for a,b in zip(keys,keys[1:]):
  if s<=b[0]+1e-7:
   t=ramp(s,a[0],b[0])
   return np.array(a[1:])*(1-t)+np.array(b[1:])*t
 return np.array(keys[-1][1:])
M=219.
maxang=35
k=[[0,0,0],[6,0,0],[37,-13,6],[51,-14,5],[114,cos(radians(29))*maxang,-sin(radians(29))*maxang],[M-15,0,0],[M,0,0]]
radii=[[0,31,1],[36,36,3.6],[85,16,1.5],[101,16,1.7],[152,28,3.2],[203,50,6.8],[M,54,10]]
drift=.74
def at(s):
 tx,ty=lerp(k,s)
 t=hypot(tx,ty)
 d=degrees(atan2(-ty,-tx))%360 if t>.00001 else 0
 R,o,dz,sl=pose(t,d)
 return t,d,R,o,dz,sl,R[2]+drift*(R[2,0]*R[0]+R[2,1]*R[1])
S=np.arange(0,M+.05,.1)
def setup():
 V=np.array([at(s)[-1] for s in S])
 centers=np.vstack((np.zeros(3),np.cumsum((V[:-1]+V[1:])*.05,axis=0)))
 centers[:,:2]-=centers[-1,:2]*[.62,.68]-[13.,-5.]
 print('center ranges',centers.min(0),centers.max(0))
 return centers
def points(centers,s,a):
 t,d,R,o,dz,sl,_=at(s)
 radius,amp=lerp(radii,s)
 wave=7*(a-2.3*s/M)
 r=radius+amp*(np.cos(wave)-.14*np.cos(2*wave))
 loc=centers[min(round(s*10),len(centers)-1)]+np.array([0,0,46])+np.stack([r*np.cos(a),r*np.sin(a),1.42*ramp(s,174,M)*np.cos(wave)],1)@R
 world=(loc+C)@R.T+o
 return t,d,R,loc,world,dz,sl
def check(centers,nsteps=56,collide=True):
 A=[];cols={};old=None;last=None
 for step in range(round(M/.3)+1):
  s=step*.3
  t,d,R,loc,world,dz,sl=points(centers,s,2*pi*np.arange(nsteps)/nsteps)
  rise=-205.449-world[:,2]
  xy=world[:,:2]-[-195,153.251]
  if old is not None:
   delta=(loc-old)@R.T
   shift=np.linalg.norm(delta[:,:2],axis=1);gap=delta[:,2]
   A.append([s,t,d,*(dz+rise.mean()),sl.min(),sl.max(),gap.min(),gap.max(),shift.max(),*xy.min(0),*xy.max(0),*loc.min(0),*loc.max(0)])
  old=loc
  if collide and step%4==0:
   for j in range(0,nsteps,nsteps//8):
    for name in hits(t,d,rise[j],xy[j]):cols.setdefault(name,[]).append((s,t,d,j))
 m=np.round(A,3)
 print('s,t,d,z0,z1,z2,sl1,sl2,gap,shift,x,y,-x,-y,Lx,Ly,Lz,Ux,Uy,Uz')
 print('min',m.min(0));print('max',m.max(0));print('occur',m[m.argmin(0),0]);print('occur',m[m.argmax(0),0])
 for name,y in cols.items():print(name,len(y),np.round(y[0],2),np.round(y[-1],2))
if __name__=='__main__':
 centers=setup()
 print(centers[::240].round(2))
 check(centers)
