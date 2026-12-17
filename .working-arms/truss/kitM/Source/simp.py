"""Multi-load 3D density optimization on the printable R2 design envelope.
The equivalent-density map is a guide to truss layout. Candidate CAD is re-sliced and analysed separately."""
from layout import *
from scipy.spatial import cKDTree
import shapely as sh, scipy.sparse as sp, scipy.sparse.linalg as sl
import itertools,time,sys
def brick(n):
 K=np.zeros((24,24));D=np.eye(6);D[:3,:3]+=1.;D[3:,3:]*=.5
 for a in n/np.sqrt(3):
  deriv=np.array([n[:,k]*np.prod(1+n[:,[(k+1)%3,(k+2)%3]]*a[[(k+1)%3,(k+2)%3]],axis=1)/4 for k in range(3)])
  B=np.zeros((6,24))
  for k in range(3):
   B[k,k::3]=deriv[k]
   h=(k+1)%3; B[k+3,k::3]=deriv[h];B[k+3,h::3]=deriv[k]
  K+=B.T@D@B/8
 return K
def optimize(r,step=4.,N=24):
 t=time.time()
 poly=sh.Polygon(outline(r)); prof=np.array(roof(r));nx,ny=nut(r)
 X=np.stack(np.meshgrid(np.arange(-124.,49.,step),np.arange(-32.,22.,step),np.arange(-31.+step/2,14.,step),indexing='ij'),axis=-1).reshape(-1,3)
 x,y,z=X.T
 pick=sh.contains_xy(poly,x,y)&(z<np.interp(x,*prof.T))&(np.hypot(x-nx,y-ny)>5.3)&(z>x-64)
 pick&=~(((x>-21)&(x<38)&(abs(y)<9.7)&(z>-5.0))|((x>-36)&(abs(y)<5.2)&(z>-9.6)&(z<-5)))
 X=X[pick];x,y,z=X.T;R=np.hypot(x-nx,y-ny)
 n=np.array(list(itertools.product([-1.,1.],repeat=3)))
 points,e=np.unique((X[:,None,:]+n*step/2).reshape(-1,3),axis=0,return_inverse=True)
 e=e.reshape(-1,8);dof=(e[:,:,None]*3+np.arange(3)).reshape(-1,24)
 k0=brick(n)
 a,b,c=points.T
 pad=(abs(b+20)<step*.7)&(abs(a+114)<11.)&(abs(c+9)<15) if r else (abs(a*S+b*C+50.8)<step*.7)&(abs(a*C-b*S+75)<11)&(abs(c+9)<15)
 flange=(c<-30)&(np.hypot(a-nx,b-ny)<11.4)
 fixed=np.tile(pad[:,None],(1,3));fixed[:,2]|=flange
 free=np.flatnonzero(~fixed.ravel())
 supports=(abs(y+20)<9)&(x<-100) if r else (x*S+y*C<-40)&(x*C-y*S<-63)
 # Preserve interface blocks and rod contact bands
 hard=((R<12)&(z<-23))|(supports&(abs(z+9)<12))|((x>-25)&(abs(abs(y)-7.)<2.3)&(abs(z+6.)<3))
 shell=cKDTree(X).query_ball_point(X,step*1.02,return_length=True)<7
 lower=np.where(shell,.39,.015);lower[hard]=1.
 F=[]
 for station,d in [(0,2),(28,2),(28,1),(28,-2)]:
  arr=np.zeros_like(points)
  for s in [-1,1]:
   inds=np.argsort((a-station)**2+(b-6.3*s)**2+(c+5.2)**2)[:4]
   arr[inds,abs(d)]=(s if d<0 else 1.)*.125
  F.append(arr.ravel())
 F=np.column_stack(F);R0=np.repeat(dof,24,axis=1).ravel();C0=np.tile(dof,(1,24)).ravel()
 h=cKDTree(X).sparse_distance_matrix(cKDTree(X),1.42*step,output_type='coo_matrix')
 h.data[:]=1.42*step-h.data;h=h.tocsr();hs=np.array(h.sum(axis=1)).ravel()
 target=.49*len(X);rho=lower+(1-lower)*(target-sum(lower))/sum(1-lower)
 print(r,len(X),len(free),hard.sum(),lower.mean(),pad.sum(),flange.sum(),flush=True)
 hist=[];steps=[]
 for j in range(N):
  pen=3.
  K=sp.coo_matrix(((rho[:,None]**pen*k0.ravel()).ravel(),(R0,C0)),shape=(points.size,points.size)).tocsc()
  u=np.zeros_like(F);kr=K[free,:][:,free]
  u[free,:]=sl.splu(kr,permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0.).solve(F[free,:])
  W=u[dof]; eng=(W*(k0@W)).sum(axis=1)
  val=(u*F).sum(axis=0)
  if j==0:initial=val.copy()
  w=np.array([.2,.38,.16,.26])/initial
  benefit=pen*rho**(pen-1)*(eng@w)
  filt=(h@(rho*benefit))/hs/np.maximum(rho,.03)
  lo=0;hi=max(filt)*2
  for i in range(42):
   mid=(lo+hi)/2
   update=np.clip(rho*np.sqrt(filt/mid),np.maximum(lower,rho-.16),np.minimum(1.,rho+.16))
   if sum(update)>target:lo=mid
   else:hi=mid
  hist.append(val/initial);steps.append(rho.copy())
  if j%4==0 or j==N-1:print(r,j,np.round(hist[-1],3),round(w@val,3),round(time.time()-t,1),flush=True)
  rho=update
 np.savez('topology'+str(r)+'.npz',centers=X,iteration=steps,ratios=hist,hard=hard,shell=shell,lower=lower)
if __name__=='__main__':optimize(int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]))
