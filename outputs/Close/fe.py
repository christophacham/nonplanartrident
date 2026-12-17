import sys
from geometry import *
import gmsh,skfem as sk
from skfem.models.elasticity import linear_elasticity, lame_parameters,linear_stress
from skfem.helpers import sym_grad
import scipy.sparse.linalg as spl
k=int(sys.argv[1]);h=float(sys.argv[2]);prefix=sys.argv[3]+'_'+str(h)
gmsh.initialize()
gmsh.option.setNumber('General.Terminal',0)
gmsh.model.add(prefix)
gmsh.model.occ.importShapes(sys.argv[3]+'.step')
gmsh.model.occ.synchronize()
for prop,val in [('Mesh.MeshSizeMax',h),('Mesh.MeshSizeMin',.34*h),('Mesh.MeshSizeFromCurvature',12),('Mesh.Algorithm3D',10),('General.NumThreads',3)]:
 gmsh.option.setNumber(prop,val)
gmsh.model.mesh.generate(3)
ids,xyz,_=gmsh.model.mesh.getNodes()
tets=gmsh.model.mesh.getElementsByType(4)[1].reshape(-1,4)
idx=np.zeros(max(ids)+1,int);idx[ids]=np.arange(len(ids))
points,ids=np.unique(np.round(xyz.reshape(-1,3),6),axis=0,return_inverse=True)
tet=ids[idx[tets]]
X=points[tet]
keep=abs(np.linalg.det(X[:,1:,:]-X[:,:1,:]))>1.e-7
print('thin elements removed',np.sum(~keep),flush=True)
m=sk.MeshTet(points.T,tet[keep].T).remove_unused_nodes()
gmsh.finalize()
print('volume',m.p.shape,m.t.shape,flush=True)
basis=sk.Basis(m,sk.ElementVector(sk.ElementTetP1()),intorder=1)
A=linear_elasticity(*lame_parameters(1800.,.35)).assemble(basis)
from simple import HALF,ZROD,RSEAT,SCALE,ZMAG
old='prior' in prefix
if old:HALF=5.;ZROD=-sqrt(7.5**2-HALF**2)
# attachment face at guide carriage and nut flange
x,y,z=m.p
def on(z,v):return abs(z-v)<.001
stock=False
if stock:
 if k==2:
  rail=on(x,-20)&(abs(y)<10.1)&(z>=-279.9)&(z<=-245)
  nut=on(z,-276.9)&(np.hypot(x,y+32)<11.61)
 else:
  rail=on(y,20)&(abs(x-390)<10.1)&(z>=160.9)&(z<=195)
  nut=on(z,191.885)&(np.hypot(x-358,y-36)<11.61)
else:
 from simple import P,BLOC,NUT,BOTTOM,ZB
 a=radians(TH[k]);X=P[k,0]+x*cos(a)-y*sin(a);Y=P[k,1]+x*sin(a)+y*cos(a)
 rail=on(Y,BLOC[k,1])&(abs(X-BLOC[k,0])<=10.001)&(abs(z-ZB)<15)
 nut=on(z,BOTTOM)&(np.hypot(X-NUT[k,0],Y-NUT[k,1])<=11.01)
print('clamped',rail.sum(),nut.sum(),flush=True)
assert rail.sum()>4 and nut.sum()>4
D=basis.nodal_dofs[:,rail|nut].ravel()
I=np.setdiff1d(np.arange(A.shape[0]),D)
reduced=A[I,:][:,I].tocsc()
print("diag", reduced.diagonal().min(),reduced.diagonal().max(),"components",__import__("scipy").sparse.csgraph.connected_components(reduced,directed=False)[0],"volumes",basis.dx.sum(),basis.dx.min(),flush=True)
from threadpoolctl import threadpool_limits
threadpool_limits(limits=2)
solver=spl.splu(reduced,permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0.0,options={'SymmetricMode':True})
fac=m.facets[:,m.boundary_facets()]
w=m.p[:,fac].transpose(2,1,0);cg=w.mean(axis=1);v=np.linalg.norm(np.cross(w[:,1]-w[:,0],w[:,2]-w[:,0]),axis=1)/2
xx,yy,zz=cg.T
results=[]
for pos in [0.] if stock else ([-11.39,0.,12.,27.465] if k==2 else [-8.28,0.,12.,27.955]):
 F=np.zeros(basis.N)
 # The two rod forces act along the ball-to-rod centre lines.
 # Force each bearing patch into the outer arc of its printed seat.
 for sign in (-1,1):
  points=w[:,:,1:]-np.array([sign*HALF*SCALE,ZROD*SCALE] if not old else [sign*HALF,ZROD+.05])
  axis=np.array([sign*HALF,ZROD])/7.5
  arc=(np.max(abs(np.linalg.norm(points,axis=2)-RSEAT),axis=1)<.002)
  use=arc & (abs(xx-pos)<5)&(points.mean(axis=1)@axis>1.14)
  print("seat",sign,"area",v[use].sum(),flush=True)
  assert use.sum()>3
  for j in np.flatnonzero(use):
   for node in fac[:,j]:
    F[basis.nodal_dofs[1:,node]]+=axis*(5./-axis[1])*v[j]/v[use].sum()
 assert abs(F[basis.nodal_dofs[2]].sum()+30)<1e-7
 assert abs(F[basis.nodal_dofs[1]].sum())<1e-7
 U=np.zeros_like(F);U[I]=solver.solve(F[I])
 print('residual',np.max(abs((A@U-F)[I])),np.max(abs(U)),F.sum(),flush=True)
 for _ in range(1):U[I]+=solver.solve((F-A@U)[I])
 print('corrected',np.max(abs((A@U-F)[I])),np.max(abs(U)),flush=True)
 assert np.max(abs((A@U-F)[I]))<1e-6
 defl=U[basis.nodal_dofs];tip=F@U/30
 vert=F[basis.nodal_dofs[2]]@defl[2]/30
 lip=(abs(x-pos)<=6)&(abs(y)<5.3)&(abs(z-ZMAG)<.003)
 print('Seat vertical only',vert,'equivalent drop incl. spread',tip,'max loss of gap',tip+(defl[2,lip].max() if not old else 0),flush=True)
 stress=linear_stress(*lame_parameters(1800.,.35))(sym_grad(basis.interpolate(U))).mean(axis=-1)
 vm=np.sqrt(1.5*np.sum(stress**2,axis=(0,1))-.5*np.trace(stress,axis1=0,axis2=1)**2)
 C=m.p[:,m.t].mean(axis=1);Vm=basis.dx.sum(axis=1)
 idx=np.argsort(vm);p99=vm[idx[np.searchsorted(np.cumsum(Vm[idx]),Vm.sum()*.999)]]
 print('slide / dz / vm99.9 / max / location / volume',pos,tip,p99,vm.max(),C[:,np.argmax(vm)],Vm.sum(),flush=True)
 results.append([pos,tip,p99,vm.max(),*C[:,np.argmax(vm)]])
 if pos>27: np.savez_compressed(prefix+".npz",p=m.p,t=m.t,f=fac,disp=defl,vm=vm,C=C)
np.savetxt(prefix+'.csv',results,delimiter=',',header='slide_mm,equivalent_ball_drop_mm_at_30N,vm_p99p9_MPa,peak_MPa,x_mm,y_mm,z_mm')
