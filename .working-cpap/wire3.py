from cable import *
from scipy.spatial import cKDTree
from scipy.optimize import minimize
from scipy.interpolate import make_interp_spline
n=28
N=89
def mm(m):
 v=np.linspace(0,n-3,m);S=BSpline(np.r_[np.zeros(3),np.arange(n-2),np.full(3,n-3)],np.eye(n),3)
 return S(v)
M=mm(N);W=mm(365)
def run(pair):
 xy,T=pair;p=fine@T
 boot=np.r_[xy,0]+np.array([-196.914,212.701,-63.309])
 tail=np.array([-157.6,363.4,-160.])
 def curve(t):return np.vstack([boot,boot+Z*t[0],t[1:-1].reshape(-1,3),tail+t[-1]*Z,tail])
 ch,pts,via,s=cable(p,xy)
 c=np.array([74.44,166.44,258.42,477.37])
 sis=np.rint(np.interp(c,s,np.arange(len(p)))).astype(int)
 ci=np.array([22,37,52,85]);tan=normal(np.gradient(p,axis=0))[sis]
 target=p[sis]
 origin=boot-np.array([-1.91,59.45,141.5])
 cuff=p[0]-unit*np.arange(0,29,2)[:,None]
 cloud=np.r_[p[::4],cuff,origin+np.array([[-8,48,159],[8,48,159],[0,48,159],[0,47,149],[0,35,153],[0,18,166],[-20,21,140],[18,21,140],[0,10,144]])]
 rad=np.r_[np.full(len(p[::4]),13.65),np.full(len(cuff),17.5),[7,7,7,6,11,15,12,12,18]]
 tree=cKDTree(cloud)
 headcloud=cKDTree(np.load('bound.npy')+origin)
 hosecloud=cKDTree(p)
 ciVec=np.gradient(p,axis=0)
 def fn(t,h):
  q=M@curve(t)
  d=np.diff(q,axis=0);l=np.linalg.norm(d,axis=1);u=d/l[:,None]
  # Sliding combs, so the cable is not fixed to the hose at all stations.
  L=538.
  el=l-L/(N-1)
  en=2*el@el+.22*(l.sum()-L)**2
  grad=(4*el+.44*(l.sum()-L))[:,None]*u
  v=np.diff(np.vstack((Z,u,-Z)),axis=0);vn=np.sqrt((v*v).sum(1)+1.e-12)
  dd=np.r_[0,l,0];R=18;er=np.maximum(0,vn*R-.5*(dd[1:]+dd[:-1]))
  en+=280*(vn@vn)+140*(er@er)
  gu=v*(560+280*R*er/vn)[:,None]
  bu=gu[:-1]-gu[1:]
  grad+=(bu-u*(bu*u).sum(1)[:,None])/l[:,None]-140*(er[:-1]+er[1:])[:,None]*u
  w=np.zeros_like(q);w[:-1]-=grad;w[1:]+=grad
  ds,ids=tree.query(q)
  miss=np.maximum(0,rad[ids]-ds)
  en+=h*miss@miss;w-=2*h*(q-cloud[ids])*(miss/(ds+1.e-9))[:,None]
  for tt,mind in [(headcloud,5.),(hosecloud,14.55)]:
   dd,jj=tt.query(q)
   m=np.maximum(0,mind-dd)
   en+=h*(m@m);w-=2*h*(q-tt.data[jj])*(m/(dd+1e-8))[:,None]
  lo=np.tile([-390.,18.,-118.],(len(q),1));lo[-17:,2]=np.linspace(-118,-167,17)
  err=np.minimum(q-lo,0)+np.maximum(q-[-19.,389.,-27.],0)
  en+=h*(err*err).sum();w+=2*h*err
  for dim,sign,where in [(0,1,-380),(1,-1,380),(1,1,10),(0,-1,-10)]:
   d0=np.maximum((q[:,dim]-where)*sign,0);dz=np.maximum(-q[:,2]-40,0)
   rr=np.sqrt(d0*d0+dz*dz+1e-8);er=np.maximum(0,6.0-rr)
   en+=h*er@er;w[:,dim]-=2*h*er/rr*d0*sign;w[:,2]+=2*h*er/rr*dz
  x0=np.maximum(q[:,0]+380,0);y0=np.maximum(380-q[:,1],0)
  rr=np.sqrt(x0*x0+y0*y0+1e-8);er=np.maximum(0,6.-rr)
  en+=h*er@er;w[:,0]-=2*h*er/rr*x0;w[:,1]+=2*h*er/rr*y0
  # circular cradle at the three saddles and the final fixed keeper
  v=q[ci]-target;ll=np.linalg.norm(v,axis=1)
  err=ll-15.6;dx=(v*tan).sum(1)
  en+=h*(err@err+dx@dx+np.sum((q[ci[-1]]-pts[-1])**2))
  w[ci]+=2*h*((err/ll)[:,None]*v+dx[:,None]*tan)
  w[ci[-1]]+=2*h*(q[ci[-1]]-pts[-1])
  rr=np.linalg.norm(q[:,None,:]-np.stack((origin+np.array([0,12,120]),origin+np.array([0,14,99]))),axis=2)
  er=np.maximum(0,34-rr);en+=h*(er*er).sum()
  for j,z in enumerate([120,99]):
   ctr=origin+np.array([0,[12,14][j],z]);w-=2*h*(q-ctr)*(er[:,j]/(rr[:,j]+1e-7))[:,None]
  gg=M.T@w
  if h>200:
   wq=W@curve(t)
   dz,iz=hosecloud.query(wq)
   err=np.maximum(0,14.05-dz)
   en+=255*err@err
   gg-=W.T@(510*(wq-p[iz])*(err/(dz+1.e-8))[:,None])
   dz,iz=headcloud.query(wq)
   err=np.maximum(0,4.5-dz)
   en+=235*err@err
   gg-=W.T@(470*(wq-headcloud.data[iz])*(err/(dz+1.e-8))[:,None])
  return en,np.r_[gg[1]@Z,gg[2:-2].ravel(),gg[-2]@Z]
 cue=np.vstack([boot,boot+[0,0,19],pts,tail]);cue[2]=pts[0]
 spline=make_interp_spline(np.r_[0,5,ci,N-1],cue,axis=0)
 guess=spline(np.linspace(0,N-1,n-2))
 t=np.r_[9.,guess[1:-1].ravel(),7.]
 for h,it in [(10,160),(390,390)]:
  opt=minimize(fn,t,args=(h,),jac=True,method='L-BFGS-B',bounds=[(4,15)]+[(None,None)]*(len(t)-2)+[(4,14)],options={'maxiter':it,'maxcor':15})
  t=opt.x
 line=W@curve(t);s1,r1=profile(line);gap=cKDTree(p).query(line)[0].min()-12.5
 v=(M@curve(t))[ci]-target
 return curve(t),np.array([s1[-1],r1,gap,max(abs(np.linalg.norm(v,axis=1)-15.6)),max(abs((v*tan).sum(1)))])

if __name__=='__main__':
 prev=np.load('finalwire.npz')
 ctrl=prev['ctrl'].copy()
 st=prev['st'].copy()
 for k in np.where((st[:,2]<.65))[0]:
  ctrl[k],st[k]=run((a['xy'][k],a['ctrl'][k]))
  print(k,st[k],flush=True)
 np.savez('bundled.npz',xy=a['xy'],ctrl=ctrl,st=st)
 print(st.min(0),st.max(0))
