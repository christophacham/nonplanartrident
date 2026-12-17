"""A paired vertical-feed OpenFOAM v1912 test for the R2 heatcore CPAP ducts.
Lengths in mm in this module. Velocity fields and OpenFOAM mesh in SI.
"""
from pathlib import Path
import numpy as np, sys
import trimesh as tm
from types import SimpleNamespace
import scipy.ndimage as nd
from stencil import vox
from analysis import mid
here=Path(__file__).resolve().parent
src=here.parents[1]/'.alps-cooling/shape'
proj=here.parent.parent
name,key,steps=sys.argv[1:4]
fine=int(sys.argv[4]) if len(sys.argv)>4 else 0
rate=float(sys.argv[5]) if len(sys.argv)>5 else 110.
args=SimpleNamespace(name=name,pressure=60,steps=int(steps),scheme='upwind',tilt=0,pitch=0)
def build(a):
 return np.r_[np.concatenate([np.linspace(a[i][0],v,int(np.ceil((v-a[i][0])/h-1e-7)),endpoint=False)for i,(v,h)in enumerate(a[1:])]),a[-1][0]]
a,b,c,d=(.36,.82,.69,1.55) if not fine else (.3,.59,.48,1.18)
x=build([(0,0),(4.5,a),(15,b),(25,c),(41,d)])
x=np.r_[-x[1:][::-1],x]
y=build([(-33,0),(-16,d),(-4.5,b),(4.5,a),(13,b),(26,d)])
z=build([(-.2,0),(0,.2),(1.2,.3 if not fine else .2),(4.2,.6 if not fine else .4),(11.0,.93 if not fine else .73),(20,c),(26.,1.2)])
k0=len(z)-1
z=np.r_[z,build([(26.,0),(97.589799,1.65 if not fine else 1.15)])[1:]]
slope=float(sys.argv[6]) if len(sys.argv)>6 else 20.
args.tilt=slope
tan=np.tan(np.deg2rad(slope))
def tilt(x,y,z):return tan*x*np.maximum(0.,(26-z)/26.2)
nx,ny,nz=[len(t)-1 for t in [x,y,z]]
X,Y,Z=np.ix_(*map(mid,(x,y,z)))
def gridmask(m,two=False):
 res=.10 if fine else .127
 if max(m.extents)<15:res=.062
 g=[np.arange(a-.6,b+.6,res) for a,b in m.bounds.T]
 v=vox(m,*g)
 coord=(abs(X) if two else X,Y,Z+tilt(X,Y,Z))
 ix=tuple(np.clip(np.rint((a-b[0])/res).astype(np.int32),0,len(b)-1) for a,b in zip(coord,g))
 return v[ix]>0
if key=='V9':
 base=proj/'.working-integral'
 duct=tm.load(base/'sideR.stl').apply_translation([0,0,.639799])
 air=tm.load(base/'cfd/R.stl').apply_translation([0,0,.639799])
else:
 duct=tm.load(src/(key+'-wall.stl'))
 air=tm.load(src/(key+'-air.stl'))
solid=gridmask(duct,True)
if key=='V9':solid|=((abs(abs(X)-16.135)**2+(Z+tilt(X,Y,Z)-20.085)**2<1.74**2)&(Y>-19)&(Y<15))
for j in (6,8,12,14,19):
 m=tm.load(proj/f'.working-dd15/hot18/heatcore/H{j}.stl').apply_scale([-1.,-1.,1.])
 solid|=gridmask(m)
solid|=((abs(X)<12)&(Y>14.5)&(Y<18)&(Z+tilt(X,Y,Z)>=23.5))
fluid=(Z<26.)&~solid
upper=gridmask(air,True)
fluid[:,:,k0:]=upper[:,:,k0:]
lip=solid[:,:,k0-1]|upper[:,:,k0]
lb,ncomp=nd.label(fluid)
fi=np.argmax(np.bincount(lb.ravel())[1:])+1;print('connected',ncomp,fluid.sum(),(lb==fi).sum(),flush=True);fluid=lb==fi
inlet=fluid[:,:,-1];mouth=inlet
area=(np.outer(np.diff(x),np.diff(y))*inlet).sum()
assert area>135
vel=rate/60000/(area*1e-6)
print('area',area,'vel',vel,'cells',fluid.sum(),'interface',k0,flush=True)
path=Path(args.name)
for sub in ['constant/polyMesh','system','0']:(path/sub).mkdir(exist_ok=True,parents=True)
np.savez_compressed(path/'mesh.npz',x=x,y=y,z=z,fluid=fluid,mouth=mouth,lip=lip,tilt=slope,pitch=0,k0=k0,vel=vel,rate=rate)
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
  if axis==2 and A is a:
   out=np.zeros_like(m)
   out[k0-1]=m[k0-1]&~lip
   B['outlet'].append((A[out],faces[out]))
   m&=~out
  B['walls'].append((A[m],faces[m]))
 for j,faces in [(0,fs[0,:,:,::-1]),(-1,fs[-1])]:
  A=cells[j]
  k=A!=-1
  if axis==2 and j==-1:regions={'inlet':inlet}
  elif axis<2:regions={'outlet':k}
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
fld('U','0 1 -1 0 0 0 0','uniform (0 0 0)','type fixedValue; value uniform (0 0 %.9g);'%(-vel),'type pressureInletOutletVelocity; value uniform (0 0 0);','type noSlip;','Vector')
V=vel
for name,dim,num,wall in [('k','0 2 -2 0 0 0 0',1.5*(V*.07)**2,'kqRWallFunction'),('omega','0 0 -1 0 0 0 0',V*70,'omegaWallFunction')]:
 a='uniform %g'%num
 fld(name,dim,a,'type fixedValue; value '+a+';','type inletOutlet; inletValue '+a+'; value '+a+';','type '+wall+'; value '+a+';')
fld('nut','0 2 -1 0 0 0 0','uniform 0','type calculated; value uniform 0;','type calculated; value uniform 0;','type nutkWallFunction; value uniform 0;')
save('constant/transportProperties','transportModel Newtonian; nu [0 2 -1 0 0 0 0] 1.5e-5;')
save('constant/turbulenceProperties','simulationType RAS; RAS { RASModel kOmegaSST; turbulence on; printCoeffs on; }')
save('system/controlDict','''application simpleFoam; startFrom latestTime; startTime 0; stopAt endTime;
endTime %d; deltaT 1; writeControl timeStep; writeInterval 40; purgeWrite 4; writeFormat binary; writePrecision 8;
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
SIMPLE { nNonOrthogonalCorrectors 1; consistent no; }
relaxationFactors {fields {p 0.25;} equations {U 0.57; k 0.6; omega 0.6;} }''')
