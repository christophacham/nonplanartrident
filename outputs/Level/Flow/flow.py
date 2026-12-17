"""Generate separate serial OpenFOAM cases for V31. Run in Flow below Dual."""
import numpy as np,sys,os,re
from pathlib import Path
from math import pi
from scipy.interpolate import PchipInterpolator
import ast
src=Path('../twin.py').read_text() if Path('../twin.py').exists() else Path('twin.py').read_text()
st=np.array(ast.literal_eval(re.search('^stations=(.*)',src,re.M)[1]))
offset=ast.literal_eval(re.search('^offset=(.*)',src,re.M)[1])
def points(j,m):
 # Parameter s along bend outer path, u back to front, w left to right.
 # Map outer arc and lip to inner wall by monotone interpolation
 last=273.6+12*pi+16.5
 steps=[191.8,195,199,206,213,217,229,245.4,264,273.6,273.6+12*pi,last]
 count=np.rint(np.array([4,5,8,7,4,11,17,16,8,25,12])*m).astype(int)
 s=np.concatenate([np.linspace(l,r,n,endpoint=False) for l,r,n in zip(steps,steps[1:],count)]+[[last]])[:,None,None]
 u=np.linspace(0,1,round(16*m)+1)[None,:,None]
 w=np.linspace(0,1,round(10*m)+1)[None,None,:]
 a=np.clip((s-273.6)/24,0,pi/2)
 x0=17.5-24*np.cos(a)+np.maximum(s-273.6-12*pi,0)+6*np.clip((213-s)/18,0,1)
 z0=np.minimum(s,273.6)+24*np.sin(a)
 t=PchipInterpolator([191.8,213,229,245.4,264,273.6,286.4,299.4,311.4,321.4,last],[191.8,213,229,245.4,264,273.6,280.6,287.7,294.5,303.4,282.6+4*pi+14.5])(s)
 a1=np.clip((t-282.6)/8,0,pi/2)
 x1=19.5-8*np.cos(a1)+np.maximum(t-282.6-4*pi,0)+16.4*np.clip((245.4-t)/16.4,0,1)
 z1=np.minimum(t,282.6)+8*np.sin(a1)
 x=x0+u*(x1-x0);z=z0+u*(z1-z0)
 def sides(x,z):
  out=[]
  q=np.clip((x-4.5)/7,0,1)
  for k in (j,j+1):
   _,f,th,b=st.T
   l=6.3*(1-f)-113.4*f;h=63.7*(1-f)+113.4*f
   y=l+(h-l)*(k/12+.17*k/12*(1.-k/12)*(1.-f))+offset[k]*(1-f)
   y+=(1 if k==j else -1)*(np.maximum(.83,th)*.5 if k>0 and k<12 else 0)
   out.append(np.interp(z,st[:,0],y)+(1 if k==j else -1)*np.interp(z,st[:,0],b)*q)
  return out
 # tilt mesh across the passages in the turning region
 for loop in range(2):
  l,h=sides(x,z)
  yc=(l+h)/2
  slope=np.gradient(yc,axis=0)/np.maximum(np.gradient(z,axis=0),.001)
  if loop==0:
   adj=-slope/(1+slope**2)*(w-.5)*(h-l)*np.clip((z-196)/13,0,1)*np.clip((272-z)/14,0,1)
   z=z+adj
   x=x0+u*(x1-x0)+(1-u)*(6*np.clip((213-z)/18,0,1)-6*np.clip((213-s)/18,0,1))+u*16.4*(np.clip((245.4-z)/16.4,0,1)-np.clip((245.4-t)/16.4,0,1))
 y=l+w*(h-l)
 return np.stack([x,y,z],-1)*.001
def header(cl,name):
 return 'FoamFile\n{ version 2.0; format ascii; class '+cl+'; object '+name+'; }\n'
def make(j,m,target,pressure,steps,scheme='upwind'):
 p=points(j,m)
 path=Path(target)/('%02d'%(j+1))
 for sub in ['constant/polyMesh','system','0']:(path/sub).mkdir(exist_ok=True,parents=True)
 def save(f,body,cl='dictionary'):
  (path/f).write_text(header(cl,Path(f).name)+body+'\n')
 def mesh(name,typ,d):save('constant/polyMesh/'+name,str(len(d))+'\n(\n'+'\n'.join(d)+'\n)\n',typ)
 def vec(v):return ['(%.10g %.10g %.10g)'%tuple(t) for t in v.reshape((-1,3))]
 mesh('points','vectorField',vec(p))
 dims=np.array(p.shape[:3])-1
 v=np.arange(np.prod(dims+1)).reshape(dims+1)
 c=np.arange(np.prod(dims)).reshape(dims)
 F=[];O=[];D=[];B={'inlet':[],'outlet':[],'walls':[]}
 for axis in range(3):
  q=v.transpose(axis,(axis+1)%3,(axis+2)%3)
  cells=c.transpose(axis,(axis+1)%3,(axis+2)%3)
  fs=np.stack([q[:,:-1,:-1],q[:,1:,:-1],q[:,1:,1:],q[:,:-1,1:]],axis=-1)
  O.append(cells[:-1].ravel());D.append(cells[1:].ravel());F.append(fs[1:-1].reshape((-1,4)))
  B['walls' if axis else 'inlet'].append((cells[0].ravel(),fs[0,:,:,::-1].reshape((-1,4))))
  B['walls' if axis else 'outlet'].append((cells[-1].ravel(),fs[-1].reshape((-1,4))))
 o=np.concatenate(O);n=np.concatenate(D);f=np.concatenate(F)
 ind=np.lexsort((n,o));o=o[ind];n=n[ind];f=f[ind]
 bc=[]
 for key,pairs in B.items():
  w0=len(o)
  for ow,fa in pairs:
   f=np.vstack([f,fa]);o=np.r_[o,ow]
  bc.append('%s { type %s; nFaces %d; startFace %d; }'%(key,'wall' if key=='walls' else 'patch',len(o)-w0,w0))
 mesh('boundary','polyBoundaryMesh',bc)
 mesh('owner','labelList',list(map(str,o)));mesh('neighbour','labelList',list(map(str,n)))
 mesh('faces','faceList',['4(%d %d %d %d)'%tuple(a) for a in f])
 area=np.cross(p[:,1:,1:]-p[:,:-1,:-1],p[:,:-1,1:]-p[:,1:,:-1])/2
 A=area.sum(axis=(1,2));area0=A[0,2]
 def med(q):return (q[1:]+q[:-1])*.5
 C=p
 for ax in [0,1,2]:C=(np.take(C,range(dims[ax]),axis=ax)+np.take(C,range(1,dims[ax]+1),axis=ax))/2
 t=np.gradient(C.mean((1,2)),axis=0)
 t/=np.linalg.norm(t,axis=1)[:,None]
 V=np.sqrt(2*pressure/1.2)
 speed=V*.55*area0/np.sum(med(A)*t,axis=1)
 U=(t*speed[:,None])[:,None,None,:]+C*0
 np.savez(path/'mesh.npz',p=p,area=A)
 def fld(name,dim,ival,il,ol,wall,typ='Scalar'):
  save('0/'+name,'dimensions ['+dim+'];\ninternalField '+ival+';\nboundaryField\n{\ninlet { '+il+' }\noutlet { '+ol+' }\nwalls { '+wall+' }\n}', 'vol'+typ+'Field')
 fld('p','0 2 -2 0 0 0 0','uniform 0','type totalPressure; p0 uniform %g; value uniform %g;'%(pressure/1.2,pressure/2.4),'type fixedValue; value uniform 0;','type zeroGradient;')
 fld('U','0 1 -1 0 0 0 0','nonuniform List<vector>\n%d\n(\n'%len(o[:np.prod(dims)])+'\n'.join(vec(U))+'\n)','type pressureInletOutletVelocity; value uniform (0 0 %g);'%(V*.55),'type pressureInletOutletVelocity; value uniform (%g 0 0);'%(V*.55),'type noSlip;','Vector')
 for name,dim,num,wall in [('k','0 2 -2 0 0 0 0',1.5*(V*.07)**2,'kqRWallFunction'),('omega','0 0 -1 0 0 0 0',V*70,'omegaWallFunction')]:
  a='uniform %g'%num
  fld(name,dim,a,'type fixedValue; value '+a+';','type inletOutlet; inletValue '+a+'; value '+a+';','type '+wall+'; value '+a+';')
 fld('nut','0 2 -1 0 0 0 0','uniform 0','type calculated; value uniform 0;','type calculated; value uniform 0;','type nutkWallFunction; value uniform 0;')
 save('constant/transportProperties','transportModel Newtonian; nu [0 2 -1 0 0 0 0] 1.5e-5;')
 save('constant/turbulenceProperties','simulationType RAS; RAS { RASModel kOmegaSST; turbulence on; printCoeffs on; }')
 save('system/controlDict','''application simpleFoam; startFrom latestTime; startTime 0; stopAt endTime;
endTime %d; deltaT 1; writeControl timeStep; writeInterval 50; purgeWrite 3; writeFormat ascii; writePrecision 8;
writeCompression off; timeFormat general; timePrecision 6; runTimeModifiable false;'''%steps)
 save('system/fvSchemes','''ddtSchemes { default steadyState; }
gradSchemes { default cellLimited Gauss linear 1; }
divSchemes {
default none;
div(phi,U) bounded Gauss %s;
div(phi,k) bounded Gauss upwind;
div(phi,omega) bounded Gauss upwind;
div((nuEff*dev2(T(grad(U))))) Gauss linear;
}
laplacianSchemes { default Gauss linear limited 0.6; }
interpolationSchemes { default linear; }
snGradSchemes { default limited 0.6; }
wallDist { method meshWave; }'''%scheme)
 save('system/fvSolution','''solvers {
 p {solver GAMG; tolerance 1e-8; relTol 0.05; smoother GaussSeidel; cacheAgglomeration true; agglomerator faceAreaPair; nCellsInCoarsestLevel 15; mergeLevels 1;}
 "(U|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-8; relTol 0.1; nSweeps 1; }
}
SIMPLE { nNonOrthogonalCorrectors 0; consistent no; }
relaxationFactors {fields {p 0.25;} equations {U 0.65; k 0.6; omega 0.6;} }''')
 print(j+1,dims,np.prod(dims),area0,flush=True)
if __name__=='__main__':
 for j in list(map(int,sys.argv[5].split(','))) if len(sys.argv)>5 else range(1,13):
  make(j-1,float(sys.argv[2]),sys.argv[1],float(sys.argv[3]),int(sys.argv[4]))
