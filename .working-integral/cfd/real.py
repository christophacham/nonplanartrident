from geom import *
from analysis import mid,read
import scipy.ndimage as nd
from types import SimpleNamespace
fine=int(sys.argv[1]);rate=float(sys.argv[2])
args=SimpleNamespace(name=sys.argv[3],pressure=60,steps=int(sys.argv[4]),scheme='upwind',tilt=0,pitch=0)
tdata=np.load(('FB' if fine else 'BB')+'.npz')
xs,ys,zs=[tdata[k] for k in 'xyz']
h=.92 if fine else 1.18
# finer cells outside the original bed-focused flow box
def grow(v,lo,hi):
 a=np.arange(v[0]-h,lo,-h)[::-1];b=np.arange(v[-1]+h,hi,h)
 t=np.r_[a,v,b]
 return np.r_[np.concatenate([np.linspace(a,b,int(np.ceil((b-a)/h-1.e-5)),endpoint=False) for a,b in zip(t[:-1],t[1:])]),t[-1]]
x=grow(xs,-48,46);y=grow(ys,-37,79);z=np.r_[zs,np.arange(zs[-1]+h,179,h)]
nx,ny,nz=[len(t)-1 for t in [x,y,z]];k0=len(zs)-1
def tilt(x,y,z):return 0
fluid=np.zeros((nx,ny,nz),bool)
ii,jj=[np.searchsorted(a,mid(t))-1 for a,t in [(xs,x),(ys,y)]]
sel=np.ix_(np.clip(ii,0,len(xs)-2),np.clip(jj,0,len(ys)-2))
fluid[:,:,:k0]=tdata['body'][sel]<3
fluid[:,:,:k0] &= ((ii>=0)&(ii<len(xs)-1))[:,None,None] & ((jj>=0)&(jj<len(ys)-1))[None,:,None]
lip=tdata['lip'][sel];mouth=tdata['mouth'][sel]
X,Y,Z=np.ix_(*map(mid,(x,y,z)))
def gridmask(k,isTwo):
 m=tm.load(k+'.stl')
 res=.13
 g=[np.arange(a-.52,b+.52,res) for a,b in m.bounds.T]
 v=vox(m,*g)
 coord=(abs(X) if isTwo else X,Y,Z)
 ix=tuple(np.clip(np.rint((a-b[0])/res).astype(np.int32),0,len(b)-1) for a,b in zip(coord,g))
 return v[ix]>0
key=sys.argv[5]
wall=gridmask('skin'+key,True)
oldlip=(abs(X-0.0)>12.9)&(abs(X)<19.13)&(Y>-16.1)&(Y<14.6)&((abs(X)-16.135)**2+(Z-19.445)**2 < 2.93**2)
fluid &= ~wall & ~((abs(abs(X)-16.135)**2+(Z-19.445)**2<1.74**2)&(Y>-19)&(Y<15))
lip=wall[:,:,k0-1]
flow=gridmask(key,True)|gridmask('upper9',False)
# Mesh below the selection plane comes from actual solids. Only add the upper airway.
flow[:,:,:k0]=False
lip|=flow[:,:,k0]
# Seal the joint at the inlet
fluid|=flow
# Match a short 15 mm hose entry to the elbow passage.
theta=np.deg2rad(44);ca=np.cos(theta);sa=np.sin(theta)
off=-X*ca+(Y-18)*sa
rad=(X*sa+(Y-18)*ca)**2+(Z-166)**2
fluid|=(off>30)&(rad<np.clip(9.55-(off-37)*2.05/9,7.5,9.55)**2)
lb,ncomp=nd.label(fluid)
fi=np.argmax(np.bincount(lb.ravel())[1:])+1;print('connected',ncomp,fluid.sum(),(lb==fi).sum(),(lb[0,:,-35:]==fi).sum(),flush=True);fluid=lb==fi
assert fluid[0,:,-35:].sum()>100
inlet=fluid[0]&(mid(z)[None,:]>100)
area=(np.outer(np.diff(y),np.diff(z))*inlet).sum()*ca
vel=rate/60000/(area*1e-6)
print('area',area,'vel',vel,'cells',fluid.sum(),'interface',k0,flush=True)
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
  if axis<2:
   out=np.zeros_like(m)
   if axis==0:out=m&(mid(z)[None,None,:]<24.59)&(abs(x[1:-1,None,None])>39.99)
   if axis==1:out=m&(mid(z)[None,:,None]<24.59)&(y[1:-1,None,None]>25.99)
   B['outlet'].append((A[out],faces[out]))
   m=m&~out
  if axis==2 and A is a:
   out=np.zeros_like(m)
   out[k0-1]=m[k0-1]&~lip
   B['outlet'].append((A[out],faces[out]))
   m&=~out
  B['walls'].append((A[m],faces[m]))
 for j,faces in [(0,fs[0,:,:,::-1]),(-1,fs[-1])]:
  A=cells[j]
  k=A!=-1
  if axis==0 and j==0:regions={'inlet':inlet,'outlet':k&~inlet}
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
fld('U','0 1 -1 0 0 0 0','uniform (0 0 0)','type fixedValue; value uniform (%.9g %.9g 0);'%(vel*ca,-vel*sa),'type pressureInletOutletVelocity; value uniform (0 0 0);','type noSlip;','Vector')
V=vel
for name,dim,num,wall in [('k','0 2 -2 0 0 0 0',1.5*(V*.07)**2,'kqRWallFunction'),('omega','0 0 -1 0 0 0 0',V*70,'omegaWallFunction')]:
 a='uniform %g'%num
 fld(name,dim,a,'type fixedValue; value '+a+';','type inletOutlet; inletValue '+a+'; value '+a+';','type '+wall+'; value '+a+';')
fld('nut','0 2 -1 0 0 0 0','uniform 0','type calculated; value uniform 0;','type calculated; value uniform 0;','type nutkWallFunction; value uniform 0;')
save('constant/transportProperties','transportModel Newtonian; nu [0 2 -1 0 0 0 0] 1.5e-5;')
save('constant/turbulenceProperties','simulationType RAS; RAS { RASModel kOmegaSST; turbulence on; printCoeffs on; }')
save('system/controlDict','''application simpleFoam; startFrom latestTime; startTime 0; stopAt endTime;
endTime %d; deltaT 1; writeControl timeStep; writeInterval 30; purgeWrite 3; writeFormat binary; writePrecision 8;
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
