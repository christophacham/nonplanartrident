"""Static FEA screen for the 39C axial screw slide. mm, MPa, N. python elastic.py loaded 1.1"""
import sys,gmsh,numpy as np
from skfem import MeshTet,Basis,ElementVector,ElementTetP1,asm
from skfem.models.elasticity import linear_elasticity,lame_parameters
from scipy.sparse.linalg import splu
part=sys.argv[1]
h=float(sys.argv[2])
gmsh.initialize()
gmsh.option.setNumber('General.Terminal',0)
gmsh.model.occ.importShapes(part+'.step')
gmsh.model.occ.synchronize()
gmsh.option.setNumber('Mesh.MeshSizeMin',h*.36)
gmsh.option.setNumber('Mesh.MeshSizeMax',h)
gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',10)
gmsh.option.setNumber('Mesh.MeshSizeExtendFromBoundary',0)
gmsh.option.setNumber('General.NumThreads',3)
gmsh.model.mesh.generate(3)
tags,xyz,_=gmsh.model.mesh.getNodes()
idx=np.empty(tags.max()+1,dtype=int);idx[tags]=np.arange(len(tags))
p=xyz.reshape(-1,3);t=idx[gmsh.model.mesh.getElementsByType(4)[1].reshape(-1,4)]
gmsh.finalize()
m=MeshTet(p.T,t.T)
b=Basis(m,ElementVector(ElementTetP1()),intorder=1)
E=1200.;nu=.35;mu,lamb=E/2/(1+nu),E*nu/(1+nu)/(1-2*nu)
print(part,h,len(t),len(p),flush=True)
K=asm(linear_elasticity(*lame_parameters(E,nu)),b).tocsc()
x,y,z=p.T
def ann(a,c,y1,y2):
 return (np.abs(np.hypot(x-a,z-c)-2.502)<.025)&(y>=y1-.01)&(y<=y2+.01)
def ix(sel):return np.flatnonzero(sel)
def group(d):
 assert np.any(d)
 return b.nodal_dofs[:,d]
def push(rhs,nodes,force):
 g=group(nodes)
 rhs[g]+=np.array(force)[:,None]/g.shape[1]
def pct(v,q):
 i=v.argsort()
 return v[i][np.searchsorted(np.cumsum(vol[i]),q*np.sum(vol))]
def vec(x,y,z):return np.array([x,y,z])
if part=='loaded':
 guides=[(11,101),(28,118)]
 stuck=ann(*guides[0],9.75,13.76)|ann(*guides[1],9.75,13.76)
 drive=(np.abs(x-21.02)<.001)&(y>=44)&(y<=51.65)&(np.abs(z-101)<1.0)
 hook=ann(7,110.7,10.74,14.75)
 seat=(np.abs(np.hypot(x-33.95,y-26.70)-2.502)<.022)&(z>=98.59)&(z<102.61)
 upper=seat&(z>101.65)
 lower=seat&(z<99.55)
 print('selected nodes',*[np.sum(k)for k in (stuck,drive,hook,upper,lower)])
else:
 stuck=(abs(x)<.001)
 drive=(abs(y-14.92)<.001)&(x>=19)&(z>=96)
 hook=ann(33,136.7,10.74,14.75)
 seat=(abs(y-4)<.001)&(np.abs(np.hypot(x-28,z-118)-2.68)<.47)
free=np.setdiff1d(np.arange(b.N),group(stuck).ravel())
import pyamg
from scipy.sparse.linalg import cg

A=K[free][:,free].tocsr()
X=p-p.mean(0)
block=np.hstack([np.tile(np.eye(3),(len(p),1)),np.column_stack([np.cross(X,d).reshape(-1)for d in np.eye(3)])])
pc=pyamg.smoothed_aggregation_solver(A,B=block[free],smooth=('energy',{'krylov':'cg'}),strength='symmetric').aspreconditioner()
def solve(rhs):
 v,info=cg(A,rhs,M=pc,rtol=2.e-7,maxiter=400)
 print('solve',info,np.linalg.norm(A@v-rhs)/np.linalg.norm(rhs))
 assert info==0
 return v
P=m.p.T[m.t.T];D=P[:,1:]-P[:,:1]
vol=abs(np.linalg.det(D))/6;inv=np.linalg.inv(D)
for load in [0,10,20]:
 rhs=np.zeros(b.N)
 if part=='loaded':
  push(rhs,drive,[-5,0,0])
  push(rhs,hook,[3/np.sqrt(2),0,3/np.sqrt(2)])
  # Side force on the screw, borne only by the insert at z=85, represented as a statically equivalent force couple
  pu=load*(85-z[lower].mean())/(z[upper].mean()-z[lower].mean())
  push(rhs,upper,[0,pu,0]);push(rhs,lower,[0,load-pu,0])
 else:
  push(rhs,hook,[-3/np.sqrt(2),0,-3/np.sqrt(2)])
  push(rhs,drive,[0,load,0]);push(rhs,seat,[-5,0,0])
 sol=np.zeros(b.N);sol[free]=solve(rhs[free]);U=sol[b.nodal_dofs].T
 d=np.linalg.norm(U,axis=1);e=U[m.t.T];g=inv@(e[:,1:]-e[:,:1])
 st=mu*(g+g.transpose(0,2,1))+lamb*np.trace(g,axis1=1,axis2=2)[:,None,None]*np.eye(3)
 vm=np.sqrt(1.5*np.sum((st-np.trace(st,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3)**2,axis=(1,2)))
 print('pin, vol, displacement peak, drive, seat, vm99, vm999, vmPeak, Znormal99.9',load,*[round(k,5)for k in (sum(vol),d.max(),d[drive].max(),d[seat].max(),pct(vm,.99),pct(vm,.999),vm.max(),pct(np.abs(st[:,1,1]),.999))],flush=True)
 if part=='loaded' and load==10:np.savez('fea'+str(h)+'.npz',u=U,p=p,faces=m.facets.T[m.boundary_facets()],vm=vm,t=t)
