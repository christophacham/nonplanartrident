from pathlib import Path
import ctypes as ct,numpy as np,sys,time
from scipy.optimize import minimize
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree
from numpy.linalg import norm
import multiprocessing as mp
data=np.load('../snap/corr.npz')
paths=[data[f] for f in 'hcp']
table=np.loadtxt('../snap/Fit data.csv',delimiter=',',skiprows=1)
n=24;S=23;step=S*3+2;nd=step*3+6
lib=ct.CDLL(str(Path('rods.so').resolve()))
arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
energy=lib.solve;energy.argtypes=[arr,arr,arr,arr];energy.restype=ct.c_double
def seg(p):return np.r_[0,np.cumsum(norm(np.diff(p,axis=0),axis=1))]
def sample(p,z):
 l=seg(p);return np.stack([np.interp(z,l,v)for v in p.T],axis=-1)
def fit(p,N):
 return sample(p,np.linspace(0,seg(p)[-1],N))
sb=BSpline(np.arange(-3,n+4),np.eye(n+3),3)
M=sb(np.linspace(0,n,721));D1=sb.derivative()(np.linspace(0,n,721));D2=sb.derivative(2)(np.linspace(0,n,721))
def unit(p):return p/norm(p,axis=-1,keepdims=True)
V=[[[.7193398,-.69465837,0],[0,0,-1]],[[0,0,-1],[0,0,-1]],[[0,0,-1],[.10091,.9949,0]]];V=unit(np.array(V,float))
def ends(loc):
 a=np.array([[-228.09363082,203.20528504,-38.809],[-196.914,212.701,-63.309],[-195.0039959,153.251,-54.809]])
 b=np.array([[-142,363.4,-160],[-157.6,363.4,-160],[-197.25480375,399.,-54.779]])
 return np.array([a+[loc[0]-125,loc[1]-122.451,0],b]).transpose(1,0,2)
def poles(x,loc):
 q=x[:step*3].reshape(3,step)
 cp=np.empty((3,n+3,3))
 cp[:,2:-2]=q[:,2:].reshape(3,S,3)
 cp[:,[0,-1]]=cp[:,[2,-3]]+V*q[:,:2,None]
 cp[:,[1,-2]]=(6*ends(loc)-cp[:,[0,-1]]-cp[:,[2,-3]])*.25
 return cp
def seed(j):
 x=np.empty(nd)
 for k in range(3):
  p=fit(paths[k][j],n+1);s=seg(p)
  x[k*step:k*step+2]=s[-1]*2/n
  x[k*step+2:(k+1)*step]=(p[1:-1]-np.diff(p,2,axis=0)/6).flatten()
 h,c,p=[d[j] for d in paths]
 for i,l in enumerate([74.44,166.44,258.42,477.37,120.44,212.44]):
  cl=c if i<4 else p;ds=seg(cl)
  ix=np.argmin(norm(cl-sample(h,l),axis=1))
  x[-6+i]=ds[ix]/ds[-1]*n*20
 return x
def shift(x,xy,uv):
 x=x.copy();d=np.array([uv[0]-xy[0],uv[1]-xy[1],0.])
 y=x[:-6].reshape(3,step)[:,2:].reshape(3,S,3)
 y+=np.linspace(1.,0.,n+1)[None,1:-1,None]*d
 return x
L0=np.array([496.372162705,516.472425248,464.92401146])
bounds=([(14.,65.)]*2+[(None,None)]*(step-2))*3+[(53,192),(138,288),(208,370),(436,475),(111,260),(216,390)]
def opt(loc,x,L=L0,stages=None,rads=(40,18,27)):
 if stages is None:stages=[(4,9,4,4,200),(45,80,50,66,260),(250,380,620,550,390)]
 a=np.array([loc[0]-125,loc[1]-122.451,*L,0.,0.,0.,0.,*rads])
 g=np.empty(nd);r=np.empty(18)
 def fn(x):return energy(x,g,a,r),g.copy()
 for row in stages:
  a[5:9]=row[:4]
  o=minimize(fn,x,jac=True,method='L-BFGS-B',bounds=bounds,options={'maxiter':row[4],'maxcor':23,'ftol':3e-12})
  x=o.x
 return x
def examine(loc,x,L=L0):
 cp=poles(x,loc);p=M@cp;v=D1@cp;ac=D2@cp
 rr=norm(v,axis=2)**3/(norm(np.cross(v,ac),axis=2)+1.e-8)
 length=np.array([seg(w)[-1]for w in p]);top=-20-p[:,:,2].max(1)-[9.5,3,2]
 a=np.array([loc[0]-125,loc[1]-122.451,*L,10.,10.,10.,10.,40.,18.,27.])
 g=np.empty(nd);r=np.empty(18);energy(x,g,a,r)
 h,c,t=p
 gaps=[cKDTree(a).query(b)[0].min()-offset for a,b,offset in [(h,c,12.5),(h,t,11.5),(c,t,5)]]
 r=r.reshape(-1,3);throat=np.abs(r[:,0])+abs(r[:,1])*r[:,2]+np.array([3.6]*4+[2.8]*2)*r[:,2]
 return np.r_[length-L,rr.min(1),gaps,top,throat[:4].max(),throat[4:].max(),np.abs(r[:,:2]).max()],p
def job(j):
 loc=table[j,1:3]
 x=opt(loc,seed(j));s,p=examine(loc,x)
 return j,x,s
if __name__=='__main__':
 t=time.time()
 if sys.argv[1]=='check':
  j=111;x=seed(j);loc=table[j,1:3];a=np.array([loc[0]-125,loc[1]-122.451,*L0,10.,10.,10.,10.,40.,18.,27.]);g=np.empty(nd);r=np.empty(18)
  e=energy(x,g,a,r);g2=g.copy()
  for i in range(nd):
   v=x.copy();v[i]+=1e-5;y=energy(v,g2,a,r);v[i]-=2e-5;z=energy(v,g2,a,r)
   d=(y-z)/2e-5
   if abs(d-g[i])>1e-3:print(i,d,g[i])
  print('check',time.time()-t)
 else:
  jobs=list(range(122)) if sys.argv[1]=='full' else [0,1,11,111,121,61,6,10,33,44,66,119]
  results=[]
  with mp.Pool(3)as pool:
   for j,x,s in pool.imap(job,jobs):
    results.append(x)
    print(j,round(time.time()-t,2),s.round(2).tolist(),flush=True)
  np.save('fixed'+sys.argv[1],results)
