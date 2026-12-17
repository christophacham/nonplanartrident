import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree
from scipy.optimize import minimize
from pathlib import Path
from numpy.linalg import norm
C=Path('../.working-cpap')
Z=np.array([0.,0.,1.])
O=np.array([-195.004,153.251,-204.809])
def port(y):
 return np.array([-195.41897+(y-417.1)*.10091/.9949,y,-54.779])
A=port(399.)
V=port(398.)-A;V/=norm(V)
B=O+[.00022,.00006,150.]
def bmat(n,l):return BSpline(np.r_[np.zeros(3),np.arange(n-2),np.full(3,n-3)],np.eye(n),3)(np.linspace(0,n-3,l))
def seg(p):return np.r_[0,norm(np.diff(p,axis=0),axis=1).cumsum()]
def sample(p,s):
 d=seg(p)
 return np.stack([np.interp(s,d,x)for x in p.T],axis=-1)
def fine(p,l=540):return sample(p,np.linspace(0,seg(p)[-1],l))
def rad(p):
 d=np.diff(p,axis=0);v=norm(d,axis=1);return .5*(v[1:]+v[:-1])/(1.e-10+norm(np.diff(d/v[:,None],axis=0),axis=1))
def load(f,k):
 if k==-1:
  p=np.load(C/(('hose' if f=='motion496' else 'cable')+'.npy'))
  return fine(p[:np.argmin(abs(p[:,2]+160))+1],700)
 u=np.load(C/(f+'.npz'))['ctrl'][k];return bmat(len(u),701)@u
def state(k):
 xy=np.zeros(2) if k==-1 else np.load(C/'motion496.npz')['xy'][k]; return xy,load('motion496',k),load('bundled',k)
n=26;N=101
M=bmat(n,N);W=bmat(n,1101)
def trial(k,L=430,R=30,mode=0):
 xy,h,c=state(k);o=B+[*xy,0]
 def curve(t):return np.vstack([o,o+Z*t[0],t[1:-1].reshape(-1,3),A+V*t[-1],A])
 # clearance to CPAP and cable, with allowance for clip bodies
 dh=seg(h);hc=cKDTree(h);cc=cKDTree(c)
 cushion=np.min(abs(dh[:,None]-np.array([74,166,258,477])),axis=1)<7
 pad=cKDTree(np.vstack([sample(h,[74,166,258,477]),sample(h,[74,166,258,477])]))
 base=O+[*xy,0]
 hood=base+np.array([[0,18,166],[-10,27.6,166],[-16,33.4,166],[-21.58,38.8,166],[-28,45,166],[0,60,135],[0,15,146],[22,12,141],[-22,12,141]])
 tree=cKDTree(np.vstack([hood,base+np.array([[0,60,124],[0,34,138],[-15,38,139],[15,38,139],[0,51,142]])]))
 # aim for the inner edge of the arc around the left of the machine
 pts=sample(h,np.array([69,130,190,250,302]))
 tng=sample(h,np.array([69,130,190,250,302])+2)-pts
 normal=np.cross(tng,Z); normal/=norm(normal,axis=1)[:,None]
 guide=pts+normal*19;guide[:,2]=np.clip(guide[:,2],-77,-29)
 guide[0,2]=-29
 idx=np.array([30,45,56,67,77])
 # regular cubic open knot spacing
 p0=np.vstack([o,o+Z*23,o+[-19,-5,31],guide[:4],[-254,343,-88],[-212,356,-79],A+V*20,A])
 if mode==1:
  p0[2:7]+=np.array([28,-19,-2])
  p0[2]=o+[10,12,30]
  p0[3]=o+[18,63,27]
  p0[4]=.6*p0[3]+.4*p0[6]
 if mode==2:
  p0[2:6]+=np.array([-12,-39,-12])
  p0[2]=o+[-5,-15,29]
  p0[3]=o+[-38,-30,25]
 if mode==3:
  p0[2:6]+=np.array([46,-26,-13])
  p0[2]=o+[21,0,29]
  p0[3]=o+[70,4,21]
  p0[4]=.45*p0[3]+.55*p0[6]
 if mode==4:
  p0[2:7]+=np.array([12,17,8])
  p0[2]=o+[-3,18,28]
  p0[3]=o+[-12,61,25]
  p0[4]=.5*p0[3]+.5*p0[6]
 guess=fine(p0,n-2)
 x0=np.r_[6.,guess[1:-1].ravel(),6.]
 ii,jj=np.triu_indices(N,7)
 low=np.tile([-375.,16.,-95.],(N,1)); high=np.tile([-15.,375.,-23.4],(N,1));high[-10:,1]=399
 # upper corner of cutter unit
 def fun(t,j):
  p=M@curve(t);d=np.diff(p,axis=0);l=np.sqrt((d*d).sum(1)+1.e-12);u=d/l[:,None]
  err=l-L/(N-1);dl=sum(l)-L
  w=[.9,8.,130.][j];w2=[4,45,270][j]
  e=24*(err@err)+w*dl**2;g=u*(48*err+2*w*dl)[:,None]
  v=np.diff(np.vstack((Z,u,-V)),axis=0);vn=np.sqrt((v*v).sum(1)+1e-10)
  rr=np.full(len(v),R+6.);rr[:17]=R
  dd=np.r_[0,l,0]
  loss=np.maximum(0,vn*rr-(dd[1:]+dd[:-1])*.5)
  e+=1500*vn@vn+w2*2*loss@loss
  gu=v*(3000+4*w2*rr*loss/vn)[:,None]
  bu=gu[:-1]-gu[1:];g+=(bu-u*(bu*u).sum(1)[:,None])/l[:,None]-w2*2*(loss[1:]+loss[:-1])[:,None]*u
  gp=np.zeros_like(p);gp[:-1]-=g;gp[1:]+=g
  er=np.minimum(p-low,0)+np.maximum(p-high,0)
  e+=w2*(er*er).sum();gp+=2*w2*er
  for tr,gap in [(hc,14.7),(cc,8.6),(tree,17.0)]:
   D,I=tr.query(p,distance_upper_bound=21)
   ix=np.where(D<21)[0]
   if tr is tree:ix=ix[ix>4]
   if len(ix):
    delta=np.minimum(D[ix]-(gap+(2.2*cushion[I[ix]] if tr is hc else 0)),0)
    e+=w2*delta@delta;gp[ix]+=2*w2*(p[ix]-tr.data[I[ix]])*(delta/(D[ix]+1.e-8))[:,None]
  # Crossbow and idler
  b=np.array([-328.,82.,-116.]);u0=np.array([-402.,-10.,-84.])
  v0=p-np.minimum(b,np.maximum(u0,p));d0=np.sqrt((v0*v0).sum(1)+1e-8)
  delta=np.minimum(d0-7,0);e+=w2*delta@delta;gp+=2*w2*v0*(delta/d0)[:,None]
  # protect centre segment from folding over itself
  v0=p[ii]-p[jj];dsq=(v0*v0).sum(1);sel=dsq<144.
  if sel.any():
   dr=np.sqrt(dsq[sel]+1e-7);delta=dr-12.;e+=w2*delta@delta;dg=2*w2*v0[sel]*(delta/dr)[:,None]
   np.add.at(gp,ii[sel],dg);np.add.at(gp,jj[sel],-dg)
  # softly attract to inside of the hose
  wt=np.array([.04,.075,.10,.055,.007])*[1,.5,.15][j]
  dist=p[idx]-guide
  e+=np.sum(wt[:,None]*dist**2);gp[idx]+=2*wt[:,None]*dist
  gg=M.T@gp
  return e,np.r_[gg[1]@Z,gg[2:-2].ravel(),gg[-2]@V]
 for j,steps in enumerate([210,245,265]):
  res=minimize(fun,x0,jac=True,args=(j,),method='L-BFGS-B',bounds=[(4.5,9)]+[(None,None)]*(len(x0)-2)+[(4.5,9)],options={'maxiter':steps,'ftol':2.e-10,'maxcor':18})
  x0=res.x
 q=curve(x0);p=W@q;ds=seg(p)
 st=[ds[-1],min(rad(p)),max(p[:,2]),min(p[:,2]),hc.query(p)[0].min()-11.5,cc.query(p)[0].min()-5,tree.query(p[59:])[0].min()-15]
 return q,np.array(st)
if __name__=='__main__':
 import sys,time
 t=time.time()
 for k in [-1,0,10,110,120,60,55,65]:
  q,s=trial(k,float(sys.argv[1]))
  print(k,s.round(2),round(time.time()-t,2),flush=True)
  if k==-1:print((W@q)[::80].round(1),flush=True)
