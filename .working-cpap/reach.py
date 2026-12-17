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
M=mat(53)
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
i,j=np.triu_indices(len(M),5)
def paths(xy,seed,L=496.372,R=34,maxit=380):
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
  v=np.diff(u,axis=0)
  vn=np.sqrt((v*v).sum(1)+1.e-12)
  bend=vn*R-(ell[1:]+ell[:-1])/2
  err=np.maximum(0,bend)
  energy+=1000*(vn@vn)+170*(err@err)
  gu=v*(2000+340*R*err/vn)[:,None]
  bu=np.zeros_like(u);bu[1:]+=gu;bu[:-1]-=gu
  g+=(bu-u*(bu*u).sum(1)[:,None])/ell[:,None]
  g[:-1]-=170*err[:,None]*u[:-1];g[1:]-=170*err[:,None]*u[1:]
  gp=np.zeros_like(p);gp[:-1]-=g;gp[1:]+=g
  # ceiling and walls. Allow hose to dip under the upper 2020s.
  lim=np.clip((-p[:,2]-42)*1.05,0,14)
  low=np.array([-367.5,23.,-109.])-lim[:,None]*np.array([1,-0,0])
  high=np.array([-22.5,367.5,-33.5])+lim[:,None]*np.array([1,1,0])
  low[-10:,2]=np.linspace(-110,-178,10)
  er=np.minimum(p-low,0)+np.maximum(p-high,0)
  energy+=98*(er*er).sum()
  gp+=196*er
  gp[:,2]+=196*1.05*((lim>0)&(lim<14))*(abs(er[:,0])+np.maximum(er[:,1],0))
  # keep the return clear of the motion of the tool and its cable boot
  vec=p-[xs-195,ys+179,-80];vec[:,2]=0
  rr=np.sqrt((vec*vec).sum(1)+1e-8);dist=np.maximum(0,64-rr);dist[:5]=0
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
 for h,it in [(1,round(.76*maxit)),(27,round(.24*maxit))]:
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
