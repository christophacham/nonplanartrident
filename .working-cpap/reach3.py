import numpy as np
from scipy.optimize import minimize
from scipy.interpolate import BSpline
from scipy.spatial.distance import cdist
import os,sys
n=18
unit=np.array([-.7193398,.69465837,0])
A0=np.array([-195.004,153.251,-204.809])+np.array([0,18,166])+46*unit
E=np.array([-142.,363.4,-160.])
Z=np.array([0.,0.,1.])
def mat(m):
 v=np.linspace(0,n-3,m)
 S=BSpline(np.r_[np.zeros(3),np.arange(n-2),np.full(3,n-3)],np.eye(n),3)
 return S(v)
M=mat(81)
fine=mat(451)
# route cue points from the centerd assembly
def seed():
 w=np.load('hose.npy')
 w=w[:5*70]
 w=np.r_[w,[E]]
 d=np.r_[0,np.linalg.norm(np.diff(w,axis=0),axis=1).cumsum()]
 s=np.argmin(abs(w[:,2]+160)+abs(w[:,0]+142)+abs(w[:,1]-363.4))
 w=w[:s+1];d=d[:s+1]
 a=np.stack([np.interp(np.linspace(0,d[-1],n-2),d,w[:,j]) for j in range(3)],axis=-1)
 return np.r_[[A0],a,[E]]
orig=seed()
i,j=np.triu_indices(len(M),7)
def paths(xy,seed,L=496.372,R=34,maxit=600):
 o=A0+[*xy,0]
 def curve(t):return np.vstack([o,o+unit*t[0],t[1:-1].reshape(-1,3),E+t[-1]*Z,E])
 xs,ys=xy
 def val(t,h):
  p=M@curve(t)
  d=np.diff(p,axis=0);ell=np.sqrt((d*d).sum(1));lens=ell.sum()
  # spring energy, target uniform chord length
  rest=L/(len(M)-1)
  dl=ell-rest
  energy=3*(dl@dl)+h*(lens-L)**2
  u=d/ell[:,None]
  g=u*(6*dl+2*h*(lens-L))[:,None]
  # turn energy and finite minimum radius
  v=np.diff(np.vstack((unit,u,-Z)),axis=0)
  vn=np.sqrt((v*v).sum(1)+1.e-12)
  dd=np.r_[0,ell,0]
  bend=vn*R-(dd[1:]+dd[:-1])/2
  err=np.maximum(0,bend)
  energy+=1800*(vn@vn)+960*(err@err)
  gu=v*(3600+1920*R*err/vn)[:,None]
  bu=gu[:-1]-gu[1:]
  g+=(bu-u*(bu*u).sum(1)[:,None])/ell[:,None]
  g-=960*(err[:-1]+err[1:])[:,None]*u
  gp=np.zeros_like(p);gp[:-1]-=g;gp[1:]+=g
  # ceiling and walls. Allow hose to dip under the upper 2020s.
  low=np.tile(np.array([-386.,22.,-107.]),(len(p),1))
  high=np.array([-23.,384.,-34.])
  low[-15:,2]=np.linspace(-110,-177,15)
  er=np.minimum(p-low,0)+np.maximum(p-high,0)
  energy+=200*(er*er).sum()
  gp+=400*er
  # top rails. rounded keepout where the tube can pass underneath the rail
  dz=np.maximum(-p[:,2]-40,0)
  for dim,sign,where in [(0,1,-380),(1,-1,380)]:
   d0=np.maximum((p[:,dim]-where)*sign,0)
   rr=np.sqrt(d0*d0+dz*dz+1.e-8)
   er=np.maximum(0,12.75-rr)
   energy+=190*(er@er)
   gp[:,dim]-=380*er/rr*d0*sign
   gp[:,2]+=380*er/rr*dz
  # Rear-left 2020 corner post extends the full height.
  vx=np.maximum(p[:,0]+380,0);vy=np.maximum(380-p[:,1],0)
  rr=np.sqrt(vx*vx+vy*vy+1.e-8)
  er=np.maximum(0,13.15-rr)
  energy+=210*(er@er)
  gp[:,0]-=420*er/rr*vx
  gp[:,1]+=420*er/rr*vy
  # keep the return clear of the motion of the tool and its cable boot
  vec=p-[xs-195,ys+179,-80];vec[:,2]=0
  rr=np.sqrt((vec*vec).sum(1)+1e-8);dist=np.maximum(0,66-rr);dist[:7]=0
  energy+=28*dist@dist;gp-=56*(dist/rr)[:,None]*vec
  # approximate keepout for the toolhead and stationary loop
  vec2=p[i]-p[j];ll=np.sqrt((vec2*vec2).sum(1)+1e-9)
  ar=np.maximum(0,31.-ll)
  if ar.any():
   energy+=45*(ar@ar)
   grad2=-90*(ar/ll)[:,None]*vec2
   np.add.at(gp,i,grad2);np.add.at(gp,j,-grad2)
  gg=M.T@gp
  return energy,np.concatenate(([gg[1]@unit],gg[2:-2].ravel(),[gg[-2]@Z]))
 start=np.array(seed)
 a=(o-start[0]);start+=np.outer(np.linspace(1,0,n)**1.6,a)
 start[-2,2]=max(-150,start[-2,2])
 t=np.r_[max(8,min(14,(start[1]-o)@unit)),start[2:-2].ravel(),max(8,min(14,(start[-2]-E)@Z))]
 for h,it in [(1,round(.7*maxit)),(95,round(.3*maxit))]:
  res=minimize(val,t,args=(h,),method='L-BFGS-B',jac=True,bounds=[(7.,19.)]+[(None,None)]*(len(t)-2)+[(7.,19.)],options={'maxiter':it,'ftol':1e-10,'maxcor':16})
  t=res.x
 pts=curve(t)
 return pts
def stats(p):
 x=fine@p
 v=np.diff(x,axis=0);dl=np.linalg.norm(v,axis=1);u=v/dl[:,None]
 r=(dl[1:]+dl[:-1])/2/(np.linalg.norm(np.diff(u,axis=0),axis=1)+1e-8)
 # clearance to lid plane and top frame, 19mm OD.
 xp,yp,zp=x.T
 dx=np.minimum(xp+380,-10-xp);dy=np.minimum(yp-10,380-yp);dz=np.maximum(-zp-40,0)
 g=np.hypot(np.maximum(np.minimum(dx,dy),0),dz)
 return np.array([sum(dl),min(r),min(g)-9.5,min(-zp)-29.5,min(xp)+390.5,390.5-max(yp)])
if __name__=='__main__':
 from time import time
 t=time();print(orig[0],orig[-1],A0)
 for xy in [(0,0),(-125,0),(-125,-125),(-125,125),(125,125),(125,-125),(0,125)]:
  q=paths(xy,orig,496.372,39)
  print(xy,stats(q).round(2),round(time()-t,2),flush=True)
