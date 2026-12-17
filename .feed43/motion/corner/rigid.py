from prepare import *
def m(v,f):return tm.Trimesh(v,f,process=False)
def shape(g):return m(*mesh(g))
def cm(parts):
 mgr=tm.collision.CollisionManager()
 for k,g in parts.items():mgr.add_object(str(k),g)
 return mgr
def far(q):return np.r_[q.bounds[0],q.bounds[1]]
def test(a,b,offset,lim=2.5):
 T=tm.transformations.translation_matrix(offset)
 mgr=cm(b);r=[]
 for k,part in a.items():
  if part.bounds[1,2]+offset[2]<-375:continue
  if mgr.in_collision_single(part,T):
   hit,ns=mgr.in_collision_single(part,T,return_names=True);r.append((0,k,','.join(sorted(ns))))
  else:
   dist,n=mgr.min_distance_single(part,T,return_name=True);r.append((dist,k,n))
 best=sorted(r,key=lambda v:v[0])
 print([(round(dist,4),str(k),z[:90])for j,(dist,k,z)in enumerate(best) if j<2 or dist<lim][:35],flush=True)
 return best
def setup():
 origin=np.array([-195.004,153.251,-204.809]);head={};gan={};frame={};slide={};more={}
 for n,(v,f)in pickle.load(open('../../.working-wire-motion/newhead.pkl','rb')).items():
  if n=='31_57' or n.startswith('rail'):continue
  head[n]=m(v+origin,f)
 for i,n,c,b,q in pickle.load(open('../../.working-dd15/hw/printstudy/feed/line.pkl','rb')):
  if i in [4,5]:head['boot'+str(i)]=q
 for f in sorted(Path('../../FYSETC StealthChanger/source/FYSETC_mesh_parts').glob('*.stl')):
  idx=int(f.name[:2])
  if idx in [7,8,11,12,25,26]:continue
  q=tm.load(f)
  q.apply_translation([-195+3.815,153.251+5.60,-204.809-3.161]);more['FY'+str(idx)]=q
 for i,n,c,b,q in pickle.load(open('../../.working-dd15/hw/10.pkl','rb')):
  if b[5]<-370 or i in (193,228,201,361,362,391,406,421):continue
  (slide if 261<=i<=269 else gan if 157<=i<=271 or 287<=i<=292 or 334<=i<=346 else frame)[i]=q
 return head,gan,frame,slide,more
def raised():
 bed={i:m(v+[0,0,65],f) for i,(n,(v,f),c) in enumerate(pickle.load(open('corner/bed.pkl','rb')))if i<=59}
 for i in range(16,109):
  bed['arm'+str(i)]=shape(cq.Shape.importBrep('../../.working-arms/truss/install/lift%d.brep'%i)).apply_translation([0,0,65])
 return bed
if __name__=='__main__':
 head,gan,frame,slide,more=setup()
 bed=raised()
 print('plate',bed[0].bounds,'arm16',bed['arm16'].bounds)
 print('head low',[(i,v.bounds[0,2])for i,v in head.items() if v.bounds[0,2]<-195])
 print('carriage',len(more),[(k,q.bounds.round(1).ravel().tolist())for k,q in list(more.items())[:2]])
 for u in [0,.828427,2.]:
  print('OUTWARD',u,flush=True)
  x=-125+.00378-u;y=127.549+u
  print('head vs frame',flush=True);test({**head,**slide,**more},frame,[x,y,0])
  print('head vs left joint',flush=True);test({**head,**slide,**more},{i:q for i,q in gan.items()if 157<=i<=196 or i in [292,291,345,346]},[x,0,0])
  print('bridge vs chassis',flush=True);test(gan,{k:v for k,v in frame.items() if k not in (282,360)},[0,y,0],.01)
  print('head vs flat bed',flush=True);test({**head,**slide,**more},bed,[x,y,0])
  print('gantry vs flat bed',flush=True);test(gan,bed,[0,y,0])
