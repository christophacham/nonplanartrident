from geom import *
import scipy.ndimage as ndi
from analysis import read,mid
import re
from types import SimpleNamespace
name=sys.argv[1]
kind,k=name[0],name[1]
source={'F':'T_Exact','B':'T','L':'T_Port','R':'T_Starboard','Q':'T_Low'}[kind]
fine=kind=='F'
tdata=np.load(source+'/mesh.npz')
pressure=30 if kind=='Q' else 60
tk=180 if fine else 150
args=SimpleNamespace(tilt=float(tdata['tilt']),pitch=0,name=name,pressure=pressure,steps=int(sys.argv[2]),scheme='upwind')
base={'V':.10,'M':-.40,'X':-.90}[k]
x,y,z=[tdata[f].copy() for f in 'xyz']
z+=np.clip((11.5-z)/(11.5-.36),0,1)*(.64+base)
def tilt(x,y,z):
 return np.clip(np.tan(np.radians(args.tilt))*x,-6.,6.)*np.clip((11.5-z)/(11.5-base+.2),0,1)
X,Y,Z=np.meshgrid(*map(mid,(x,y,z)),indexing='ij')
Z+=tilt(X,Y,Z)
duct=tdata['body']
body=np.where((duct==1)|(duct==2),duct,0).astype(np.uint8)
def mask(fn,shift=0):
 m=tm.load(fn)
 if shift:m.apply_translation([0.,0.,shift])
 s=.075
 low=m.bounds[0]-.24
 hi=np.minimum([41,27,25],m.bounds[1]+.24)
 g=[np.arange(a,b,s) for a,b in zip(low,hi)]
 if min(map(len,g))<2:return np.zeros_like(X,dtype=bool)
 a=vox(m,*g)
 idx=tuple(np.clip(np.rint((c-v[0])/s).astype(int),0,len(v)-1) for c,v in zip((X,Y,Z),g))
 return a[idx]>0
fan=0 if k in 'BUDEZC' else (6 if k in 'APSHV' else 20)
cover=mask('cover%d.stl'%fan)
body[(body==0)&cover]=3
if k=='B':hot=duct>=4
elif k=='U':
 # Lift the identical Bambu hotend 0.64. Tip-relative z grid is matched near the nozzle.
 hot=(duct>=4)
 old=tdata['z']
 oz=mid(old)
 Zsrc=Z-.64
 h=np.clip(np.tan(np.radians(args.tilt))*X,-6,6)
 Zsrc=np.where(Zsrc<11.5,11.5-(11.5-Zsrc)/(1-h/(11.5-old[0])),Zsrc)
 iz=np.clip(np.searchsorted(old,Zsrc)-1,0,len(oz)-1)
 hot=np.take_along_axis(hot,iz,axis=2)
else:
 hot=np.zeros_like(X,dtype=bool)
 files=sorted(glob.glob(k+'_*.stl'))
 assert files
 for fn in files:hot|=mask(fn)
 # Close internal voids of the heated core. Keep profile changes, seal central filament bore.
 hot|=(np.hypot(X,Y)<.44)&(Z>=base)
 def closeh(u,i):
  return np.maximum.accumulate(u,i)&np.flip(np.maximum.accumulate(np.flip(u,i),i),i)
 hot|=closeh(hot,0)&closeh(hot,1)&(Z>base)
print('hotend',k,hot.sum(),'coincidence',(hot&(body>0)).sum(),'cover',cover.sum(),flush=True)
body[(body==0)&hot]=4
# Approximate the two thin blower lips at the exit, closing unused rebates
mouth=(abs(X[:,:,-1]+.03)>20.33)&(abs(X[:,:,-1]+.03)<28.95)&(Y[:,:,-1]>-22.43)&(Y[:,:,-1]<5.60)
lip=(abs(X[:,:,-1]+.03)>19.56)&(abs(X[:,:,-1]+.03)<29.56)&(Y[:,:,-1]>-23.4)&(Y[:,:,-1]<6.6)
lb,num=ndi.label(body==0)
fluid=lb==np.argmax(np.bincount(lb.ravel())[1:])+1
print('cells',fluid.sum(),X.shape,'mouth area',[(np.outer(np.diff(x),np.diff(y))*(mouth&fluid[:,:,-1]&(X[:,:,-1]*s>0))).sum() for s in [-1,1]],flush=True)
path=Path(args.name)
for sub in ['constant/polyMesh','system','0']:(path/sub).mkdir(exist_ok=True,parents=True)
np.savez(path/'mesh.npz',x=x,y=y,z=z,body=body,fluid=fluid,mouth=mouth,lip=lip,tilt=args.tilt,pitch=args.pitch)
def header(cl,name):
 return 'FoamFile\n{ version 2.0; format ascii; class '+cl+'; object '+name+'; }\n'
def save(f,body,cl='dictionary'):
 (path/f).write_text(header(cl,Path(f).name)+body+'\n')
def mesh(name,typ,d):save('constant/polyMesh/'+name,str(len(d))+'\n(\n'+'\n'.join(d)+'\n)\n',typ)
dims=np.array(X.shape)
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
  regions={'outlet':k} if axis<2 else ({'walls':k} if j==0 else {'inlet':k&mouth,'outlet':k&~lip,'walls':k&lip&~mouth})
  for key,m in regions.items():B[key].append((A[m],faces[m]))
o=np.concatenate(O);n=np.concatenate(D);f=np.concatenate(F)
ind=np.lexsort((n,o));o=o[ind];n=n[ind];f=f[ind]
bc=[]
for key,pairs in B.items():
 w0=len(o)
 f=np.vstack([f]+[u[1] for u in pairs]);o=np.concatenate([o]+[u[0] for u in pairs])
 bc.append('%s { type %s; nFaces %d; startFace %d; }'%(key,'wall' if key=='walls' else 'patch',len(o)-w0,w0))
mesh('boundary','polyBoundaryMesh',bc)
mesh('owner','labelList',list(map(str,o)));mesh('neighbour','labelList',list(map(str,n)))
used=np.bincount(f.ravel(),minlength=v.size)>0
f=(used.cumsum()-1)[f]
mesh('points','vectorField',['(%.10g %.10g %.10g)'%tuple(t) for t in p.reshape((-1,3))[used]])
mesh('faces','faceList',['4(%d %d %d %d)'%tuple(a) for a in f])
pressure=args.pressure;steps=args.steps;scheme=args.scheme
V=np.sqrt(2*pressure/1.2)
def fld(name,dim,ival,il,ol,wall,typ='Scalar'):
 save('0/'+name,'dimensions ['+dim+'];\ninternalField '+ival+';\nboundaryField\n{\ninlet { '+il+' }\noutlet { '+ol+' }\nwalls { '+wall+' }\n}', 'vol'+typ+'Field')
fld('p','0 2 -2 0 0 0 0','uniform 0','type totalPressure; p0 uniform %g; value uniform %g;'%(pressure/1.2,pressure/2.4),'type totalPressure; p0 uniform 0; value uniform 0;','type zeroGradient;')
fld('U','0 1 -1 0 0 0 0','uniform (0 0 0)','type pressureInletOutletVelocity; value uniform (0 0 -3);','type pressureInletOutletVelocity; value uniform (0 0 0);','type noSlip;','Vector')
for name,dim,num,wall in [('k','0 2 -2 0 0 0 0',1.5*(V*.07)**2,'kqRWallFunction'),('omega','0 0 -1 0 0 0 0',V*70,'omegaWallFunction')]:
 a='uniform %g'%num
 fld(name,dim,a,'type fixedValue; value '+a+';','type inletOutlet; inletValue '+a+'; value '+a+';','type '+wall+'; value '+a+';')
fld('nut','0 2 -1 0 0 0 0','uniform 0','type calculated; value uniform 0;','type calculated; value uniform 0;','type nutkWallFunction; value uniform 0;')
save('constant/transportProperties','transportModel Newtonian; nu [0 2 -1 0 0 0 0] 1.5e-5;')
save('constant/turbulenceProperties','simulationType RAS; RAS { RASModel kOmegaSST; turbulence on; printCoeffs on; }')
save('system/controlDict','''application simpleFoam; startFrom latestTime; startTime 0; stopAt endTime;
endTime %d; deltaT 1; writeControl timeStep; writeInterval 30; purgeWrite 5; writeFormat binary; writePrecision 8;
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
relaxationFactors {fields {p 0.25;} equations {U 0.65; k 0.6; omega 0.6;} }''')
of=tdata['fluid']
for field in ('U','p','k','omega','nut'):
 raw=(Path(source)/str(tk)/field).read_bytes()
 a=read(raw)
 old=np.zeros(X.shape+a.shape[1:])
 old[of]=a
 if field in ('k','omega'):old[~of]=.04 if field=='k' else 900.
 fresh=old[fluid]
 f=path/'0'/field
 raw0=f.read_bytes().replace(b'format ascii',b'format binary')
 sub=b'nonuniform List<'+(b'vector' if field=='U' else b'scalar')+b'>\n%d\n('%len(fresh)+fresh.tobytes()+b')'
 f.write_bytes(re.sub(rb'(?<=internalField )uniform [^;]+',lambda m:sub,raw0))
