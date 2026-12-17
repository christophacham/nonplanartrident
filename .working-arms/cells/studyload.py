import gmsh, numpy as np,sys, time
from scipy.spatial import cKDTree
from scipy import sparse
from pathlib import Path
import pyamg
import skfem as sf 
import skfem.models.elasticity as el
from numpy.linalg import norm
def mesh(p,size=2.2):
 gmsh.initialize()
 gmsh.option.setNumber("General.Terminal",0)
 gmsh.model.add('arm')
 geom=gmsh.model.occ
 geom.importShapes(str(Path(p+'.brep').resolve()))
 geom.synchronize()
 assert len(gmsh.model.getEntities(3))==1
 for o,v in [('Mesh.MeshSizeMax',size),('Mesh.MeshSizeMin',min(1.,size*.5)),('Mesh.MeshSizeFromCurvature',12),('Mesh.Algorithm3D',10),('Mesh.MeshSizeExtendFromBoundary',0),('Mesh.Optimize',1),('General.NumThreads',2)]:gmsh.option.setNumber(o,v)
 gmsh.model.mesh.generate(3)
 tag,coord,_=gmsh.model.mesh.getNodes()
 mp=np.empty(tag.max()+1 if False else int(tag.max())+1,dtype=np.int32)
 mp[tag]=np.arange(len(tag))
 t=mp[gmsh.model.mesh.getElementsByType(4)[1]].reshape(-1,4)
 a=mp[gmsh.model.mesh.getElementsByType(2)[1]].reshape(-1,3)
 x=coord.reshape((-1,3))
 gmsh.finalize()
 return x,t,a
from tracks import field
from scipy.ndimage import map_coordinates
def apply_paths(tag,k,X,T,pow):
 # regularized local stiffness from 32 samples in each tetrahedron
 d=field(tag,k)
 coords=X[T]
 points=np.random.default_rng(816).dirichlet(np.ones(4),size=8)
 points=np.concatenate([np.roll(points,i,axis=1) for i in range(4)])
 def chunk(c):
  r=points@c
  a=map_coordinates(d,(((r.reshape(-1,3)-[-127,-33,-31])*5.-.5).T[::-1]),order=1,mode='nearest',output=np.float32)/255.
  return a.reshape(-1,len(points)).mean(axis=1)
 rho=np.concatenate([chunk(p) for p in np.array_split(coords,10)])
 return rho,np.clip(rho.astype(float)**pow,0.001,1.)[:,None]
def run(tag,k,size,pow):
 p=tag.split('_')[0]+str(k)
 t0=time.time()
 file=Path(p+'_'+str(size)+'.npz')
 if file.exists():
  dat=np.load(file)
  X,T,A=dat['X'],dat['T'],dat['A']
 else:
  X,T,A=mesh(p,size)
  np.savez(file,X=X,T=T,A=A)
 isrear=p[-1]=='2'; k=2 if isrear else 0
 rho,E=apply_paths(tag,k,X,T,pow)
 print(p,'mesh',len(X),len(T),'sec',round(time.time()-t0,1),flush=True)
 m=sf.MeshTet(X.T.copy(),T.T.copy(),sort_t=False)
 U=sf.Basis(m,sf.ElementVector(sf.ElementTetP1()),intorder=1)
 # E proportional only

 lam,mu=el.lame_parameters(E,.34)
 v=U.dx.sum(axis=1)
 print('vol',v.sum(), 'integrated mass',round(v@rho*.00105,2),flush=True)
 @sf.BilinearForm
 def stiffness(u,v,w):
  from skfem.helpers import sym_grad,ddot,trace
  iu=sym_grad(u);iv=sym_grad(v)
  return 2*mu*ddot(iu,iv)+lam*trace(iu)*trace(iv)
 K=stiffness.assemble(U)
 # rail pad constrained where MGN slide bears, lead-screw flange constrained in z
 x,y,z=X.T
 if isrear:
  pad=(abs(y+20.0003)<0.002)&(abs(x+114.2)<10.0)&(abs(z+9)<15.)
  R=np.hypot(x+82.2,y)
 else:
  sn=85/np.hypot(120,85);cs=120/np.hypot(120,85)
  Y=x*sn+y*cs+70.8
  pad=(abs(Y-20)<.002)&(abs(x*cs-y*sn+75)<10.)&(abs(z+9)<15.)
  R=np.hypot(x+55.20406,y+3.54291)
 nut=(abs(z+31)<.002)&(R<11.01)&(R>5.7)
 assert pad.sum()>=10 and nut.sum()>=5,(pad.sum(),nut.sum())
 lock=np.tile(pad[:,None],(1,3));lock[:,2]|=nut
 free=np.flatnonzero(~lock.ravel())
 K=K.tocsr()[free,:][:,free]
 # force spread over an 8mm patch of the two lower rod seats
 IX=A
 xyz=X[IX].mean(axis=1)
 area=norm(np.cross(X[IX[:,1]]-X[IX[:,0]],X[IX[:,2]]-X[IX[:,0]]),axis=1)*.5
 cx,cy,cz=xyz.T
 lower=(cz< -4.025)&(cz> -5.64)&(abs(np.hypot(abs(cy)-6.258,cz+4.042)-1.55)<.19)
 def load(pos,tag):
  w=np.zeros(len(x))
  for s in [1,-1]:
   hit=lower&(abs(cx-pos)<=4)&(cy*s>0)
   assert sum(hit)>0
   a=area[hit].copy()
   g=np.bincount(A[hit].ravel(),np.repeat(a,3),minlength=len(x))
   w+=g/g.sum()*.5*(s if tag=='twist' else 1)
  F=np.zeros_like(X);F[:,1 if tag=='y' else 2]=w
  return F.ravel()[free]
 modes=np.zeros((len(X),3,6))
 modes[:,:,:3]=np.eye(3)
 for i in range(3):modes[:,:,i+3]=np.cross(X-X.mean(axis=0),np.eye(3)[i])/25
 print('assemble',time.time()-t0, K.shape,K.nnz, 'fixed',pad.sum(),nut.sum(),flush=True)
 if False:
  from scipy.sparse.linalg import splu
  ls=splu(K.tocsc(),permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0.)
  def solve(f):return ls.solve(f)
 else:
  ml=pyamg.smoothed_aggregation_solver(K.tobsr(blocksize=(3,3)) if False else K,B=modes.reshape(-1,6)[free],max_coarse=360)
  prec=ml.aspreconditioner()
  def solve(f):
   ans,info=sparse.linalg.cg(K,f,M=prec,rtol=6.e-6,atol=0,maxiter=1800)
   assert info==0,info
   return ans
 values=[]; stress=[]; energies=[]
 cent=X[T].mean(axis=1)
 from skfem.helpers import sym_grad
 def quantile(yy,weight,q):
  idx=yy.argsort()
  cum=np.cumsum(weight[idx])
  return yy[idx][np.searchsorted(cum,cum[-1]*q)]

 for pos,kind in [(0,'z'),(28,'z'),(-11,'z'),(28,'y'),(28,'twist')]:
  f=load(pos,kind)
  u=solve(f)
  values.append(float(f@u))
  full=np.zeros(len(x)*3);full[free]=u
  eps=sym_grad(U.interpolate(full))[:,:,:,0]
  sig=2*float(mu[0]/E[0,0])*eps if False else (2*mu[:,0])*eps+np.eye(3)[:,:,None]*(lam[:,0]*np.einsum('iik->k',eps))
  hydro=np.einsum('iik->k',sig)/3
  vm=np.sqrt(1.5*np.sum((sig-np.eye(3)[:,:,None]*hydro)**2,axis=(0,1)))
  en=np.einsum('ijk,ijk->k',sig,eps)*v
  assert abs(en.sum()/(f@u)-1)<.001
  energies.append(en)
  stress.append(quantile(vm,v*rho,.995))

  print(p,pos,kind,round(f@u,5),'time',round(time.time()-t0,1),flush=True)
 print('stats',tag+str(k),size,pow,*np.round(values,6),*np.round(stress,8),flush=True)
 np.savez('energy'+tag+str(k)+'_'+str(size)+'_'+str(pow)+'.npz',scores=values,stress=stress,rho=rho,center=cent,v=v,en=energies)
if __name__=='__main__':
 for raw in sys.argv[3:]:
  tag=raw.split(':')[0]
  for k in ([int(raw.split(':')[1])] if ':' in raw else [0,2]):
   run(tag,k,float(sys.argv[1]),float(sys.argv[2]))
