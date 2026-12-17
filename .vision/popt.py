from iopt import *
from pmodel import origin,orient,yaw,pitch,R,out
from imxpose import setup
read=lambda s:pickle.load(open(s+'.pkl','rb'))
prototype=read('p73')
old=read('imx')
fixedHead=D['head']
H=read('phead-select')
def shade(c):
 return (bytes(np.clip(np.rint(255*np.asarray(c)[:3]),0,255).astype('u1'))).hex() if c is not None else '323c4f'
def mesh(rows):
 insview.rec=rows
 return fitmesh()
# saved CPAP hose + umbilical in the pocket and the two real motor supports, plus current Z-probe hardware
def services(cpap):
 rows=[]
 for i,n,x,t,c in H:
  if i==0 and not cpap:continue
  if i==9 and not cpap:continue
  if i in (0,1):
   t=t[(x[t,2].min(1)<-119)&(x[t,0].max(1)>-245)]
   ix,ind=np.unique(t,return_inverse=True);x=x[ix];t=ind.reshape(-1,3)
  rows.append((n,x,t,('ede6d7' if i==0 else '171d25')))
 return rows
def probe(dz=0):
 return [(n,v+[0,0,dz],f,shade(c)) for i,n,v,f,c in read('pbed-select') if n.startswith('Mellow') and 'lead' not in n]
def head4010():
 from zem import cq,tess
 origin0=np.array([-195.004,153.251,-204.809])
 rows=[]
 for n,(v,f) in load('.working-wire-motion/newhead').items():
  if n.startswith('rail') or n in ('31_57','35_0','35_1','35_2','35_3'):continue
  rows.append((n,v+origin0,f,'384454'if n!='31_55'else 'c58a53'))
 for i in [3,7]:
  v,f=tess(cq.Shape.importBrep('../.working-cpap/31_'+str(i)+'.brep'))
  rows.append(('fan',v+origin0,f,'18212a'))
 for k in [33,34]:
  g=tm.load(next(Path('../outputs/R2 250').glob(str(k)+' *.stl')))
  rows.append(('duct',g.vertices,g.faces,'e53632'))
 return mesh(rows)
def configure(cpap=True,dz=0,installed=False):
 rows=lights+old+probe(dz)+services(cpap)+(prototype if installed else [])
 D['kit']=mesh(rows);ray.static['kit']=tri(*D['kit'])
 D['head']=fixedHead if cpap else dualhead
 ray.static['head']=tri(*D['head'])
def lens(h=77,loc=origin):
 return loc,loc-R[:,2]*240,h
if __name__=='__main__':
 dualhead=head4010()
 # Include the rear probe, bracket exterior, panel, other modules and current service routing.
 g=np.mgrid[0:251:5,0:251:5].T.reshape(-1,2);xy=g+[-320,30.8]
 v,f=D['fixed'];bare=tri(v,f[keep[f[:,0]]])
 rows=[];details=[]
 for cp in [1,0]:
  configure(cp,7.7,True);cfg='CPAP' if cp else 'Dual 4010'
  # optical centre is placed at the front rim, clear of its own surfaces
  O=np.array([origin]+[np.array(k[0],float) for k in setup.values()])
  rays=[project(*c) for c in [lens(),*[cam(*k)for k in setup.values()]]]
  mats=np.stack([r for p,r,f in rays])
  widths=np.array([l[0] for p,r,l in rays])
  def aperture(q):
   relative=q[None,:,:]-O[:,None,:];v=np.einsum('cnk,cdk->cnd',relative,mats)
   return (np.abs(v[:,:,:2])*[1.,16/9]/v[:,:,2:3]).max(2)
  Q=np.c_[xy,np.full(len(g),-205.65)]
  ang=aperture(Q);P=np.repeat(O,len(Q),axis=0);V=(Q[None,:,:]-O[:,None,:]).reshape(-1,3)
  def clear(s,d=0):return (cast(s,P-d,V)['tfar']>.99999).reshape(4,-1)
  fixed=clear(ray.static['kit'])&clear(bare)
  seen=[];tips=[];ta=[];bc={}
  for x,y in poses:
   d=[x-125,y-122.451,0];by=[0,d[1],0]
   if y not in bc:bc[y]=clear(ray.static['beam'],by)
   seen.append(fixed&bc[y]&clear(ray.static['head'],d))
   tip=np.array([-195.004,153.251,-205.70])+d
   q=np.ones(4,bool)
   for sc,t in [(ray.static['kit'],0),(bare,0),(ray.static['head'],d),(ray.static['beam'],by)]:q&=cast(sc,O-t,tip-O)['tfar']>.99999
   tips.append(q);ta.append(aperture(tip[None,:])[:,0])
  seen=np.array(seen);tips=np.array(tips);ta=np.array(ta)
  for h in [65,77,85,90,96,100,105]:
   widths[0]=np.tan(np.radians(h/2));ok=seen&(ang<widths[:,None]);t=tips&(ta<widths)
   row=[cfg,h,t[:,0].sum(),t[:,1:].any(1).sum(),(t[:,1:].sum(1)>=2).sum(),(t.sum(1)>=2).sum(),round(ok[:,0].mean()*100,2),round(ok[:,0].mean(1).min()*100,2),round(ok.any(1).mean()*100,2),round(ok.any(1).mean(1).min()*100,2)]
   print(*row,flush=True);rows.append(row)
   if h==77:
    for (x,y),a,z in zip(poses,t,ok):details.append([cfg,x,y,*a.astype(int),round(100*z[0].mean(),2)])
 with open(out/'Coverage.csv','w')as f:
  w=csv.writer(f);w.writerow(['Head','Prototype HFOV','Tip poses 73','Tip poses existing kit','2+ views existing','2+ views with 73','Flat grid 73 mean %','Flat grid 73 min %','Four views mean %','Four views min %']);w.writerows(rows)
 with open(out/'Poses.csv','w')as f:
  w=csv.writer(f);w.writerow(['Head','X','Y','Tip 73','Tip C','Tip E','Tip F','Flat grid 73 %']);w.writerows(details)
