from run import *
import pickle,csv,os,trimesh as tm,io,zipfile
cc=ct.CDLL(str(Path('bvh.so').resolve()))
cc.create.restype=ct.c_void_p;cc.create.argtypes=[ct.c_int,arr,np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS')]
cc.test.restype=None;cc.test.argtypes=[ct.c_void_p,ct.c_int,arr,arr,arr]
root=Path('../..')
O=np.array([-195.004,153.251,-204.809])
class Tree:
 def __init__(self,obs):
  self.n=[];t=[];i=[]
  for n,(v,f) in obs.items():
   t.append(np.asarray(v)[f]);i.extend([len(self.n)]*len(f));self.n.append(n)
  self.obj=cc.create(len(i),np.require(np.vstack(t),float,'C'),np.array(i,np.int32))
 def gap(self,p,r,lim=9):
  d=np.array([lim,-1.,-1.]);cc.test(self.obj,len(p),np.require(p,float,'C'),np.require(np.broadcast_to(r,len(p)),float,'C'),d)
  return d[0],self.n[int(d[1])] if d[1]!=-1 else 'limit',int(d[2])
def mesh(g):
 v,f=g.tessellate(.024,.16);return np.array([p.toTuple()for p in v]),np.array(f)
def scenes():
 import cadquery as cq
 frame={};gan={};head={};wire={}
 for i,n,c,b,m in pickle.load(open(root/'.working-dd15/hw/10.pkl','rb')):
  if b[5]<-184 or b[2]>0 or i in [361,362] or 261<=i<=268:continue
  group=gan if 157<=i<=271 or 287<=i<=292 or 334<=i<=346 else frame
  group['10-'+str(i)]=(m.vertices,m.faces)
 for n,(v,f) in pickle.load(open(root/'.working-wire-motion/newhead.pkl','rb')).items():
  if n.startswith('rail') or n=='31_57' or v[:,2].max()<25:continue
  head[n]=(v+O,f)
 for i,n,c,b,m in pickle.load(open(root/'.working-dd15/hw/printstudy/feed/line.pkl','rb')):
  if i in [4,5]:head['cuff'+str(i)]=(m.vertices,m.faces)
 for i,n,c,b,m in pickle.load(open(root/'.working-dd15/hw/41.pkl','rb')):
  if b[5]<-180 or i==20:continue
  frame['41-'+str(i)]=(m.vertices,m.faces)
 path=next((root/'outputs/R2 250/Crossbow M3 option/Main').glob('*.step'));s=cq.importers.importStep(str(path)).val();frame['39E']=mesh(s)
 z=zipfile.ZipFile(Path.home()/'Downloads'/'R2 full routing - 65 check.zip')
 for n in z.namelist():
  if n.endswith('.stl'):
   m=tm.load(io.BytesIO(z.read(n)),file_type='stl',process=False)
   if m.bounds[1,2]>-184:wire[n[-42:]]=(m.vertices,m.faces)
 cab=cq.Shape.importBrep(str(root/'.working-cpap/PDual saddle 2.brep'))
 g=mesh(cab)
 # saddle 2 at leftmost point. guide axis maps local z to +Y and cable centre local +Y to -Z.
 a=np.load('../snap/corr.npz')['h'][0]
 p=sample(a,166.44);h=np.array([-349.2742576,293.1257424,-38.809])
 cab=((g[0]-h)@np.array([[-1.,0,0],[0,0,1],[0,-1,0.]]),g[1])
 # match right-handed local clip coordinate basis x=y cross z = +X
 cab[0][:,0]*=-1
 sn=tm.load(next(Path('../snap').glob('*.stl')));pt=(sn.vertices-[0,0,2.8],sn.faces)
 print('counts',[len(m)for m in (head,gan,frame,wire)],'saddle extents',cab[0].min(0),cab[0].max(0),flush=True)
 with open('obs.pkl','wb') as f:pickle.dump([head,gan,frame,wire,cab,pt],f)
stations=np.array([74.44,166.44,258.42,477.37,120.44,212.44])
def clipFrames(p,q,x):
 h=p[0];s=seg(h);u=np.interp(stations,s,np.linspace(0,n,len(h)))
 center=sb(u)@q[0];z=unit(sb.derivative()(u)@q[0])
 tip=np.r_[sb(x[-6:-2]*.05)@q[1],sb(x[-2:]*.05)@q[2]]
 dy=tip-center;y=unit(dy-z*(dy*z).sum(1)[:,None])
 return center,np.stack([np.cross(y,z),y,z],2)
def setup():
 global obs,cliptrees,cp,detail
 if not Path('obs.pkl').exists():scenes()
 allm=pickle.load(open('obs.pkl','rb'))
 obs=list(map(Tree,allm[:4]))
 cliptrees=[Tree({'clip':w}) for w in allm[4:]]
 cp=[];detail=[]
 for v,f in allm[4:]:
  cp.append(v[np.unique(np.round(v/.72).astype(int),axis=0,return_index=True)[1]])
  detail.append((v,f))
def assess(args):
 label,i,loc,x=args
 s,p=examine(loc,x)
 # guide locations as distances along the actual black wire / PTFE relative to tool end
 slips=[np.interp(v*.05,np.linspace(0,n,721),seg(p[1 if j<4 else 2])) for j,v in enumerate(x[-6:])]
 q=poles(x,loc);ccen,fr=clipFrames(p,q,x)
 delta=np.array([loc[0]-125,loc[1]-122.451,0])
 # contact at cable and hose ends is intentional. skip just the lead-outs at the matching ports.
 rs=[9.5,3.,2.]
 out=[];alerts=[]
 for j,(test,offset) in enumerate(zip(obs,[delta,delta*[0,1,0],0,delta])):
  vals=[]
  for k,rad in enumerate(rs):
   path=p[k]
   if j==0:path=path[[20,10,10][k]:]
   if j==2 and k==2:path=path[:-5]
   g,name,ix=test.gap(path[::2]-offset,rad,7.)
   if g<.15:alerts.append(('head gantry frame wiring'.split()[j],k,name,round(g,3),ix*2))
   vals.append(g)
  out.extend(vals)
 # Real tall clip around hose, clearance in both channels and to the other line
 clipchecks=[];tops=[];world=[]
 for l,(center,R)in enumerate(zip(ccen,fr)):
  j=int(l>=4);k=j+1;tree=cliptrees[j];M=cp[j]@R.T+center
  world.append(M);tops.append(-20-M[:,2].max())
  gaps=[]
  for t,rad in enumerate(rs):
   near=p[t]-center;near=near[(near*near).sum(1)<30**2]@R
   gd,_,_=tree.gap(near,rad,6.)
   if gd<-.012:alerts.append(('clip'+str(l),t,'hcp'[t],round(gd,3)))
   gaps.append(gd)
  clipchecks.append([gaps[0],gaps[k],gaps[3-k]])
 world=np.vstack(world)
 for j,(test,offset) in enumerate(zip(obs,[delta,delta*[0,1,0],0,delta])):
  g,name,ix=test.gap(world-offset,0.,4.0);out.append(g)
  if g<.15:alerts.append(('clip to '+str(j),name,round(g,3)))
 row=np.r_[loc,s,slips,out,np.min(clipchecks,0),min(tops)]
 return row,alerts
headers='X,Y,Hose length error,Cable length error,PTFE length error,Hose radius,Cable radius,PTFE radius,Hose cable gap,Hose PTFE gap,Cable PTFE gap,Hose lid,Cable lid,PTFE lid,Wire clip error,PTFE clip error,Guide error,Wire at saddle A,Wire at saddle B,Wire at saddle C,Wire at rear keeper,PTFE at guide A above neck,PTFE at guide B above neck,Hose to head,Cable to head,Tube to head,Hose to beam,Cable to beam,Tube to beam,Hose to frame,Cable to frame,Tube to frame,Hose to 65,Cable to 65,Tube to 65,Clips to head,Clips to beam,Clips to frame,Clips to 65,Clip to hose,Clip to captured line,Clip to adjacent line,Clip to lid'.split(',')
def series(name):
 a=np.load(name+'.npz');return [(name,i,loc,x)for i,(loc,x) in enumerate(zip(a['xy'],a['x']))]
if __name__=='__main__':
 setup();t=time.time()
 for name in sys.argv[1:]:
  jobs=series(name);allrows=[]
  with mp.Pool(3)as pool:
   for i,(row,a) in enumerate(pool.imap(assess,jobs,chunksize=5)):
    allrows.append(row)
    if a:print(name,i,row[:2],a,flush=True)
    if i%100==0:print('done',i,round(time.time()-t,1),flush=True)
  np.savetxt(name+'.csv',allrows,fmt='%.5f',delimiter=',',header=','.join(headers),comments='')
  print(name,'total',len(jobs),round(time.time()-t,1),flush=True)
