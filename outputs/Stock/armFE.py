import sys
from pivot import *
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
# attachment face at guide carriage and nut flange
x,y,z=m.p
def on(z,v):return abs(z-v)<.001
rail=on(y,BLOC[k,1])&(abs(x-BLOC[k,0])<=10.001)&(abs(z-ZB)<15)
nut=on(z,ZB-(19.95 if k==2 else 15.95))&(np.hypot(x-NUT[k,0],y-NUT[k,1])<=11.01)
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
# Equivalent distributed socket load. Fit a moment-free load at the pivot centre using nodal forces.
sel=(np.abs(np.sqrt((x-P[k,0])**2+(y-P[k,1])**2+z*z)-RADIUS)<.003)&(z<=.00001)
u=m.p[:,sel]-np.r_[P[k],0][:,None]
J=np.eye(3)
B=np.vstack([np.tile(J,(1,u.shape[1])),np.hstack([np.cross(l,J).T for l in u.T])])
tr=B.T@np.linalg.solve(B@B.T,np.eye(6)[:,:3])
print('socket nodes',len(u.T))
F=np.zeros((basis.N,3));F[basis.nodal_dofs[:,sel].T.ravel()]=tr
U=F*0
U[I]=solver.solve(F[I])
U[I]+=solver.solve((F-A@U)[I])
assert np.max(abs((A@U-F)[I]))<1.e-6
H=F.T@U
print('compliance',H)
for kg in (18,36):
 data=np.loadtxt('load%d.csv'%kg,delimiter=',',skiprows=1)
 Q=-data[:,14+k*3:17+k*3]
 R=Q@H.T
 j=np.argmax(np.linalg.norm(R,axis=1))
 disp=U@Q[j];defl=disp[basis.nodal_dofs]
 stress=linear_stress(*lame_parameters(1800.,.35))(sym_grad(basis.interpolate(disp))).mean(axis=-1)
 vm=np.sqrt(1.5*np.sum(stress**2,axis=(0,1))-.5*np.trace(stress,axis1=0,axis2=1)**2)
 C=m.p[:,m.t].mean(axis=1);Vm=basis.dx.sum(axis=1)
 idx=np.argsort(vm);p99=vm[idx[np.searchsorted(np.cumsum(Vm[idx]),Vm.sum()*.999)]]
 print('arm',k,kg,'pose',data[j,:2],Q[j],'vector deflection',R[j],'magnitude',np.linalg.norm(R[j]),'worst vertical',abs(R[:,2]).max(),'p999',p99,'local',vm.max(),'pos',C[:,np.argmax(vm)],flush=True)
 if kg==36: np.savez_compressed(prefix+'.npz',p=m.p,t=m.t,disp=defl,vm=vm,C=C,H=H)
