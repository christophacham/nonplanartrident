from analysis import *
from types import SimpleNamespace
import scipy.ndimage as ndi
from results import table
name=sys.argv[1]
which=name[0]
on=name[1]=='1'
args=SimpleNamespace(name=name,pressure=60,steps=240,scheme='upwind',tilt=0,pitch=0)
d=np.load('../../flow20/B'+which+'/mesh.npz')
x0,y0,z0=[d[f] for f in 'xyz']
zbase=z0[0]-10
ze=np.r_[zbase-12,zbase-8,zbase-5,zbase-3,zbase-1.5,zbase,np.linspace(-10.091,-3.091,7),np.linspace(-3.091,z0[0],5)[1:-1]]
xe=np.r_[43,47,52,58,65,73,82,91,100,109,118,127,136,145,153,161]
x=np.r_[-xe[::-1],x0,xe]
y=np.r_[-152,-136,-124,-114,-104,-95,-88.2,-82,-76,-69.3,-63,-57,-51,-46,-42,-39.5,y0,30,35,41,47,53,59,65,71,77,83,89,95,101,107,113,119,125,132,138.6,146,155,166]
z=np.r_[ze,z0]
X,Y,Z=np.meshgrid(*map(mid,(x,y,z)),indexing='ij')
body=np.zeros(X.shape,dtype=np.uint8)
idx=np.s_[len(xe):-len(xe),16:16+len(y0)-1,len(ze):]
body[idx]=~d['fluid']
body[(abs(X)<127)&(abs(Y)<127)&(Z<zbase)]=2
body[(abs(X)<16.5)&(Y>-16.3)&(Y<16)&(Z<z0[0])]=3
assert np.allclose(X[idx][:,0,0],mid(x0)) and np.allclose(Y[idx][0,:,0],mid(y0))
side=np.zeros((len(y)-1,len(z)-1))
slots=table('slots',False)[:,5]*1e3 if on else np.zeros(12)
def jets(sign):
 v=side.copy()
 for i,Q in enumerate(slots[::sign]):
  lo=-88.2+18.9*i+(.7 if i else 0)
  hi=-88.2+18.9*(i+1)-(.7 if i<11 else 0)
  w=np.clip(np.minimum(y[1:],hi)-np.maximum(y[:-1],lo),0,None)
  fac=(mid(z)>-10.091)&(mid(z)<-3.091)
  v+=w[:,None]*fac[None,:]*Q/((hi-lo)*7*np.diff(y)[:,None])
 assert abs((v*np.diff(y)[:,None]*np.diff(z)).sum()-slots.sum())<.01
 return v
left,right=jets(1),jets(-1)
def tilt(*a):return 0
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
F=[];O=[];D=[];B={'inlet':[],'outlet':[],'walls':[],'west':[],'east':[]}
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
  if axis==0:
   w=left if j==0 else right
   cast=(abs(mid(y)[:,None]-25.2)<=116)&(mid(z)[None,:]<-.691)
   regions={'west' if j==0 else 'east':k&(w>0),'outlet':k&~cast,'walls':k&cast&(w==0)}
   if not on:regions.pop('west' if j==0 else 'east')
  for key,m in regions.items():B[key].append((A[m],faces[m]))
o=np.concatenate(O);n=np.concatenate(D);f=np.concatenate(F)
ind=np.lexsort((n,o));o=o[ind];n=n[ind];f=f[ind]
bc=[]
for key,pairs in B.items():
 if not pairs:continue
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
 if on:
  for tag,val in [('west',left),('east',-right)]:
   if name=='p':extra='type zeroGradient;'
   elif name=='U':
    vv=val[val!=0]
    extra='type fixedValue; value nonuniform List<vector> %d ('%len(vv)+' '.join('(%.8f 0 0)'%a for a in vv)+');'
   elif name=='nut':extra='type calculated; value uniform 0;'
   else:extra='type fixedValue; value uniform '+('0.40' if name=='k' else '500')+';'
   ol+=' }\n'+tag+' { '+extra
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
relaxationFactors {fields {p 0.25;} equations {U 0.65; k 0.6; omega 0.6;} }''')
