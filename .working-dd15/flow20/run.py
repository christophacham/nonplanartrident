from geom import *
import scipy.ndimage as ndi
import argparse
P=argparse.ArgumentParser()
P.add_argument('name')
for q,v in dict(scale=1,pressure=60,tilt=0,pitch=0,steps=300,gap=.20).items(): P.add_argument('--'+q,type=float,default=v)
P.add_argument('--scheme',default='upwind')
args=P.parse_args()
sc=args.scale
def grid(p):
 a=[p[0]]
 for end,n in p[1:]:
  a.extend(np.linspace(a[-1],end,max(1,round(n*sc))+1)[1:])
 return np.array(a)
def mid(a):return (a[:-1]+a[1:])*.5
x1=grid([0,(4.5,10),(16.5,12),(30.6,21),(34,3),(40,3)])
if sc==.86:
 x1[10:20]=np.r_[5.35,6.15,6.85,7.55,8.45,9.65,11.15,12.85,14.65,16.5]
 assert np.diff(x1).min()>.1
x=np.r_[-x1[:0:-1],x1]
y=grid([-37,(-30,3),(-23.5,5),(-5.5,29),(5.5,24),(10,5),(16,5),(26,4)])
z=grid([-.64-args.gap,(-.64,1),(.36,4),(2.4,4),(11.5,10),(24.59,20)])
X,Y,Z=np.meshgrid(*map(mid,(x,y,z)),indexing='ij')
def tilt(x,y,z):
 return np.clip(np.tan(np.radians(args.tilt))*x+np.tan(np.radians(args.pitch))*y,-6.0,6.0)*np.clip(1-(z+.64+args.gap)/(11.5+.64+args.gap),0,1)
Z+=tilt(X,Y,Z)
body=np.zeros(X.shape,np.uint8)
for j,i in enumerate([36,37,34,'g56']):
 m=tm.load(args.name.split('_')[0]+str(i)+'.stl') if i in [36,37] else get(i)
 bounds=np.array([[-41,-38,-1],[41,27,25]])
 a=np.maximum(m.bounds[0]-.25,bounds[0]);b=np.minimum(m.bounds[1]+.25,bounds[1])
 s=.065
 g=[np.arange(aa,bb,s) for aa,bb in zip(a,b)]
 f=vox(m,*g)
 if i=='g56':
  # Treat the sock's interior as sealed at the hot end. Preserve concavities on the outer wall.
  f |= (np.maximum.accumulate(f,axis=0)&np.maximum.accumulate(f[::-1],axis=0)[::-1]) & (g[1][None,:,None]<6.4) & (g[2][None,None,:]<13.3)
 idx=tuple(np.clip(np.rint((c-aa)/s).astype(int),0,len(t)-1) for c,aa,t in zip((X,Y,Z),a,g))
 body[f[idx]>0]=j+1
 del f
# Local STEP nozzle and heating block, seal the bore up to the filament path
d=np.load("ref/core.npz")
f=d['v']
idx=tuple(np.clip(np.rint((c-aa)/d['s']).astype(int),0,t-1) for c,aa,t in zip((X,Y,Z),d['o'],f.shape))
body[(f[idx]>0)&(body==0)]=5
r=np.hypot(X,Y)
body[(r<=.53)&(Z>=-.64)]=6
del f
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
