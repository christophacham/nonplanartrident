from arm import *
import gmsh, time
from skfem import MeshTet,Basis,ElementVector,ElementTetP1,condense
from skfem.models.elasticity import linear_elasticity,lame_parameters
from scipy.sparse.linalg import splu
import csv
def meshfrom(f,sz):
 gmsh.initialize()
 gmsh.option.setNumber('General.Terminal',0)
 gmsh.model.add('arm')
 gmsh.model.occ.importShapes(str(f))
 gmsh.model.occ.synchronize()
 gmsh.option.setNumber('Mesh.MeshSizeMin',sz*.4)
 gmsh.option.setNumber('Mesh.MeshSizeMax',sz)
 gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',12)
 gmsh.option.setNumber('Mesh.MinimumCirclePoints',14)
 gmsh.option.setNumber('Mesh.Optimize',1)
 gmsh.option.setNumber('General.NumThreads',2)
 gmsh.model.mesh.generate(3)
 gmsh.model.mesh.optimize('')
 ids,xyz,_=gmsh.model.mesh.getNodes()
 el=gmsh.model.mesh.getElementsByType(4)[1].reshape(-1,4)
 lookup=np.zeros(ids.max()+1,np.int64);lookup[ids]=np.arange(len(ids))
 mm=MeshTet(np.ascontiguousarray(xyz.reshape(-1,3).T),np.ascontiguousarray(lookup[el].T)).remove_unused_nodes()
 gmsh.finalize()
 return mm
def calc(k,f,sz=2.4):
 t=time.time();p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
 if k=="G":a,n,_=system(k)
 if str(f).startswith("r") and k=="G":a,n,_,_=interface(k)
 mm=meshfrom(f,sz);N=mm.p.T
 bas=Basis(mm,ElementVector(ElementTetP1()))
 # stationary full rear bearing plane normal to slot
 ids=np.flatnonzero(abs((N-a)@n)<1.e-3)
 # rigid fully seated shoe centre distributed over the 14x14 contact square
 off=(N-o)@R
 jt=np.flatnonzero((abs(off[:,1])<1.e-3)&(np.max(np.abs(off[:,[0,2]]),1)<7.5))
 print('mesh',len(N),mm.nelements,len(ids),len(jt),flush=True)
 assert len(ids)>=8 and len(jt)>4
 # geometry comparison only. E=1600 MPa, nu=.35
 K=linear_elasticity(*lame_parameters(1600.,.35)).assemble(bas)
 U=np.zeros((K.shape[0],3));U[bas.nodal_dofs[:,jt].T]=np.stack([-Z,np.cross(Z,system(k)[1]),system(k)[1]],1)[None,:,:]/len(jt)
 free=bas.complement_dofs(bas.nodal_dofs[:,ids].ravel())
 fact=splu(K[free,:][:,free].tocsc())
 force=U[free]
 responses=fact.solve(force)
 q=np.diag(force.T@responses)
 print(k,str(f),sz,len(N),np.round(1000*q,3),round(time.time()-t,2),flush=True)
 return [k,f,sz,len(N),*q]
if __name__=='__main__':
 for k in sys.argv[1]:
  if sys.argv[2]=='old':
   f=next(Path('../../outputs/R2 250/'+('Forward cooler camera'if k=='G' else 'IMX415 CEF')).glob(k+' - bracket.step'))
  else:f=Path(sys.argv[2]+'/'+k+'.brep')
  r=calc(k,f,float(sys.argv[3]))
  with open(sys.argv[2]+"new.csv",'a')as file:csv.writer(file).writerow(r)
