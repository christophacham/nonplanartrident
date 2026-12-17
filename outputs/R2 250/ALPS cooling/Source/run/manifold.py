"""Isolate the rear fork to test its pressure loss and division independently."""
from pathlib import Path
import sys
import numpy as np
from analysis import mid
import scipy.ndimage as nd
import trimesh as tm
from stencil import vox
from types import SimpleNamespace
stem=Path(__file__).parent
key='Manifold'
rate=110.
args=SimpleNamespace(name=key,pressure=60,steps=160,scheme='upwind',tilt=0,pitch=0)
g=stem/'fork-reference.stl'
if not g.exists():
 import cadquery as cq
 d=cq.Shape.importBrep(str(stem.parents[1]/'.alps-integration/fork-air.brep'))
 d.exportStl(str(g),tolerance=.01,angularTolerance=.09,relative=False)
m=tm.load(g)
x=np.linspace(-40,40,133);y=np.linspace(-2,65,113);z=np.linspace(97.589799,135,63)
nx,ny,nz=[len(t)-1 for t in (x,y,z)]
X,Y,Z=np.ix_(*map(mid,(x,y,z)))
def tilt(x,y,z):return 0
gr=[np.arange(a-.6,b+.6,.15)for a,b in m.bounds.T]
vv=vox(m,*gr)
ix=tuple(np.clip(np.rint((a-b[0])/.15).astype(np.int32),0,len(b)-1) for a,b in zip((X,Y,Z),gr))
fluid=(vv[ix]>0)&(Y<50)
fluid|=(X**2+(Z-125)**2<7.5**2)&(Y>=50.)
lab,n=nd.label(fluid)
assert n==1
inlet=fluid[:,-1,:]
area=(np.outer(np.diff(x),np.diff(z))*inlet).sum();vel=rate/60000/(area*1e-6)
mouth=lip=fluid[:,:,0]
k0=0
print('inlet',area,'fluid cells',fluid.sum(),'velocity',vel,flush=True)
path=Path(args.name)
for sub in ['constant/polyMesh','system','0']:(path/sub).mkdir(exist_ok=True,parents=True)
np.savez_compressed(path/'mesh.npz',x=x,y=y,z=z,fluid=fluid,mouth=mouth,lip=lip,tilt=0,pitch=0,k0=k0,vel=vel,rate=rate)
def header(cl,name):
 return 'FoamFile\n{ version 2.0; format ascii; class '+cl+'; object '+name+'; }\n'
def save(f,body,cl='dictionary'):
 (path/f).write_text(header(cl,Path(f).name)+body+'\n')
def mesh(name,typ,d):save('constant/polyMesh/'+name,str(len(d))+'\n(\n'+'\n'.join(d)+'\n)\n',typ)
dims=np.array(fluid.shape)
p=np.stack(np.meshgrid(x,y,z,indexing='ij'),axis=-1)
p[:,:,:,2]+=tilt(*np.moveaxis(p,-1,0))
p*=.001
v=np.arange(np.prod(dims+1)).reshape(dims+1)
c=np.full(dims,-1,int);c[fluid]=np.arange(fluid.sum())
F=[];O=[];D=[];B={'inlet':[],'outlet':[],'walls':[]}
for axis in range(3):
 perm=(axis,(axis+1)%3,(axis+2)%3)
 q=v.transpose(perm)
 cells=c.transpose(perm)
 fs=np.stack([q[:,:-1,:-1],q[:,1:,:-1],q[:,1:,1:],q[:,:-1,1:]],axis=-1)
 a,b=cells[:-1],cells[1:]
 midf=fs[1:-1]
 k=(a!=-1)&(b!=-1)
 O.append(a[k]);D.append(b[k]);F.append(midf[k])
 for A,C,faces in [(a,b,midf),(b,a,midf[...,::-1])]:
  m=(A!=-1)&(C==-1)
  B['walls'].append((A[m],faces[m]))
 for j,faces in [(0,fs[0,:,:,::-1]),(-1,fs[-1])]:
  A=cells[j]
  k=A!=-1
  if axis==1 and j==-1:regions={'inlet':k}
  elif axis==2 and j==0:regions={'outlet':k}
  else:regions={'walls':k}
  for key,m in regions.items():B[key].append((A[m],faces[m]))
o=np.concatenate(O);n=np.concatenate(D);f=np.concatenate(F)
ind=np.lexsort((n,o));o=o[ind];n=n[ind];f=f[ind]
bc=[]
for key,pairs in B.items():
 w0=len(o)
 f=np.vstack([f]+[u[1] for u in pairs]);o=np.concatenate([o]+[u[0] for u in pairs])
 bc.append('%s { type %s; nFaces %d; startFace %d; }'%(key,'wall' if key=='walls' else 'patch',len(o)-w0,w0))
mesh('boundary','polyBoundaryMesh',bc)
np.savez_compressed(path/'index.npz',left=o[:len(n)],right=n,owner=o[len(n):],nf=sum(len(a) for a,b in B['inlet']),no=sum(len(a) for a,b in B['outlet']))
mesh('owner','labelList',list(map(str,o)));mesh('neighbour','labelList',list(map(str,n)))
used=np.bincount(f.ravel(),minlength=v.size)>0
f=(used.cumsum()-1)[f]
mesh('points','vectorField',['(%.10g %.10g %.10g)'%tuple(t) for t in p.reshape((-1,3))[used]])
mesh('faces','faceList',['4(%d %d %d %d)'%tuple(a) for a in f])
pressure=args.pressure;steps=args.steps;scheme=args.scheme
V=np.sqrt(2*pressure/1.2)
def fld(name,dim,ival,il,ol,wall,typ='Scalar'):
 save('0/'+name,'dimensions ['+dim+'];\ninternalField '+ival+';\nboundaryField\n{\ninlet { '+il+' }\noutlet { '+ol+' }\nwalls { '+wall+' }\n}', 'vol'+typ+'Field')
fld('p','0 2 -2 0 0 0 0','uniform 0','type zeroGradient;','type fixedValue; value uniform 0;','type zeroGradient;')
fld('U','0 1 -1 0 0 0 0','uniform (0 0 0)','type fixedValue; value uniform (0 %.9g 0);'%(-vel),'type pressureInletOutletVelocity; value uniform (0 0 0);','type noSlip;','Vector')
V=vel
for name,dim,num,wall in [('k','0 2 -2 0 0 0 0',1.5*(V*.07)**2,'kqRWallFunction'),('omega','0 0 -1 0 0 0 0',V*70,'omegaWallFunction')]:
 a='uniform %g'%num
 fld(name,dim,a,'type fixedValue; value '+a+';','type inletOutlet; inletValue '+a+'; value '+a+';','type '+wall+'; value '+a+';')
fld('nut','0 2 -1 0 0 0 0','uniform 0','type calculated; value uniform 0;','type calculated; value uniform 0;','type nutkWallFunction; value uniform 0;')
save('constant/transportProperties','transportModel Newtonian; nu [0 2 -1 0 0 0 0] 1.5e-5;')
save('constant/turbulenceProperties','simulationType RAS; RAS { RASModel kOmegaSST; turbulence on; printCoeffs on; }')
save('system/controlDict','''application simpleFoam; startFrom latestTime; startTime 0; stopAt endTime;
endTime %d; deltaT 1; writeControl timeStep; writeInterval 40; purgeWrite 3; writeFormat binary; writePrecision 8;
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
laplacianSchemes { default Gauss linear %s; }
interpolationSchemes { default linear; }
snGradSchemes { default %s; }
wallDist { method meshWave; }'''%(scheme,'limited 0.5' if args.tilt else 'uncorrected','limited 0.5' if args.tilt else 'uncorrected'))
save('system/fvSolution','''solvers {
p {solver GAMG; tolerance 1e-8; relTol 0.05; smoother GaussSeidel; cacheAgglomeration true; agglomerator faceAreaPair; nCellsInCoarsestLevel 15; mergeLevels 1;}
"(U|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-8; relTol 0.1; nSweeps 1; }
}
SIMPLE { nNonOrthogonalCorrectors 0; consistent no; }
relaxationFactors {fields {p 0.25;} equations {U 0.57; k 0.6; omega 0.6;} }''')
