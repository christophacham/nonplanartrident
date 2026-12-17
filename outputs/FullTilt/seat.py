import sys
from geometry import *
import gmsh,skfem as sk
from skfem.models.elasticity import linear_elasticity, lame_parameters,linear_stress
from skfem.helpers import sym_grad
import scipy.sparse.linalg as spl
k=int(sys.argv[1]);h=float(sys.argv[2]);prefix='FE'+str(k)+'_'+str(h)
gmsh.initialize()
gmsh.option.setNumber('General.Terminal',0)
gmsh.model.add(prefix)
gmsh.model.occ.importShapes(str(HERE/'STEP parts'/(LABELS[k]+' carriage.step')))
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
# attachment face at guide carriage and nut flange
x,y,z=m.p
def on(z,v):return abs(z-v)<.001
if k==2:
 rail=on(x,-94.2)&(abs(y)<10)&(z>=16.4)&(z<=54)
 nut=on(z,16.4)&(x>=-107)&(x<=-60)&(abs(y)<=10)
else:
 # The face normal to Y at global Y = -135.8 mm contacts each front rail block.
 d=x*np.sin(radians(TH[k]))+y*np.cos(radians(TH[k]))
 print('rail plane',d.min(),flush=True)
 rail=on(d,-50.8)&(z>21.39)&(z<51.31)
 nut=on(z,20.4)&(np.hypot(x+57.515,y-[-6.81,6.81][k])<=11.02)
print('clamped',rail.sum(),nut.sum(),flush=True)
assert rail.sum()>4 and nut.sum()>4
D=basis.nodal_dofs[:,rail|nut].ravel()
I=np.setdiff1d(np.arange(A.shape[0]),D)
reduced=A[I,:][:,I].tocsc()
print("diag", reduced.diagonal().min(),reduced.diagonal().max(),"components",__import__("scipy").sparse.csgraph.connected_components(reduced,directed=False)[0],"volumes",basis.dx.sum(),basis.dx.min(),flush=True)
from threadpoolctl import threadpool_limits
threadpool_limits(limits=2)
solver=spl.splu(reduced,permc_spec='COLAMD',diag_pivot_thresh=0.0,options={'SymmetricMode':True})
fac=m.facets[:,m.boundary_facets()]
w=m.p[:,fac].transpose(2,1,0);cg=w.mean(axis=1);v=np.linalg.norm(np.cross(w[:,1]-w[:,0],w[:,2]-w[:,0]),axis=1)/2
xx,yy,zz=cg.T
results=[]
for pos in [*np.arange(-12.,28.,2.),27.465,27.5,28.]:
 F=np.zeros(basis.N)
 for sign in [-1,1]:
  use=(abs(xx-pos)<5)&(abs(yy-sign*5)<1.29)&(zz<-6.29)&(zz>-7.12)
  assert use.sum()>2
  for j in np.flatnonzero(use):
   for node in fac[:,j]:F[basis.nodal_dofs[2,node]]-=5.*v[j]/v[use].sum()
 assert abs(F.sum()+30)<1.e-8
 U=np.zeros_like(F);U[I]=solver.solve(F[I])
 print('residual',np.max(abs((A@U-F)[I])),np.max(abs(U)),F.sum(),flush=True)
 for _ in range(1):U[I]+=solver.solve((F-A@U)[I])
 print('corrected',np.max(abs((A@U-F)[I])),np.max(abs(U)),flush=True)
 assert np.max(abs((A@U-F)[I]))<1e-6
 defl=U[basis.nodal_dofs];tip=F@U/30
 stress=linear_stress(*lame_parameters(1800.,.35))(sym_grad(basis.interpolate(U))).mean(axis=-1)
 vm=np.sqrt(1.5*np.sum(stress**2,axis=(0,1))-.5*np.trace(stress,axis1=0,axis2=1)**2)
 C=m.p[:,m.t].mean(axis=1);Vm=basis.dx.sum(axis=1)
 idx=np.argsort(vm);p99=vm[idx[np.searchsorted(np.cumsum(Vm[idx]),Vm.sum()*.999)]]
 print('slide / dz / vm99.9 / max / location / volume',pos,tip,p99,vm.max(),C[:,np.argmax(vm)],Vm.sum(),flush=True)
 results.append([pos,tip,p99,vm.max(),*C[:,np.argmax(vm)]])
 if k==2 and pos==27.465: np.savez_compressed("rear30.npz",p=m.p,t=m.t,f=fac,disp=defl,vm=vm,C=C)
np.savetxt(prefix+'.csv',results,delimiter=',',header='slide_mm,vertical_compliance_mm_at_30N,vm_p99p9_MPa,peak_MPa,x_mm,y_mm,z_mm')
if k==2:np.savez_compressed(prefix+'.npz',p=m.p,t=m.t,f=fac,disp=defl,vm=vm,C=C)
