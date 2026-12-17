from base import *
from id72.positions import setup as cfg
from PIL import Image,ImageDraw,ImageFont
import ray,trimesh as tm,cadquery as cq,json,os
w=Path('../.daylight');out=Path('../outputs/R2 250/Daylight options')
exec(Path('illum/draw.py').read_text().split('def mesh')[1].split('def setupCAD')[0].join(['def mesh','']))
def tess(g):
 v,f=g.tessellate(.025,.25);return np.array([a.toTuple()for a in v]),np.array(f)
old={n.split('/')[-1]:tess(g.moved(t))for g,n,t,c in cq.Assembly.load(str(w/'backup80B/80 Wired assembly.step'))}
stationary={k:m for k,m in old.items() if not k.startswith(('L','DL3'))}
L158=tess(cq.importers.importStep('../outputs/R2 250/Daylight/Daylight 158.step').val())
camgroup=sum([read('id72/r7/'+k)for k in 'CEFG'],[])
ray.D['kit']=mesh([(v,f,c)for k,v,f,c in camgroup])
ray.D['head']=mesh([(v,f,'ce2429' if k=='78-0' else '3e464e')for k,v,f in heads['4010']])
for k in ['head','kit']:ray.static[k]=tri(*ray.D[k])
ray.static['fixed']=fixed;ray.shift=np.zeros(3)
grid=np.c_[np.mgrid[-320:-69:1,30.8:281:1].reshape(2,-1).T,np.full(251*251,-205.7)]
bed=np.vstack([np.c_[np.mgrid[-320:-69:2,30.8:281:2].reshape(2,-1).T,np.full(126*126,z)] for z in [-205.65,-285,-400]])
wire=np.load(w/'wire2.npy');wire=wire[(wire[:,0]<-365)&(wire[:,1]<320)&(wire[:,2]>-100)]
pcb=json.load(open(w/'pcb.json'))
def make(l):
 new={}
 if l==0:return new
 center=165 if l==270 else 102
 for k,(v,f) in stationary.items():
  if k[0]!='R':continue
  v=v.copy()
  if l==158:
   if 'Daylight' in k:
    v,f=L158;v=v@np.array([[0,1,0],[.573576,0,-.81915],[-.81915,0,-.573576]])+[0,165,-65]
   elif 'baffle' in k:v[:,1]=165+(v[:,1]-165)*.39
   else:v[:,1]+=49.45454-98.82353 if k[1]=='2' else 99-49.45455
  v[:,0]=-390-v[:,0];v[:,1]+=center-165
  new['L'+k[1:]]=(v,f[:,::-1])
 # jumper envelope, inside the corner
 p=[[-304,-4,-60],[-346,-5,-52],[-367,1,-52],[-371,18,-56],[-390,21,-60],[-395,30,-61],[-395,center-(109.5 if l==270 else 62),-61]]
 for j,(a,b) in enumerate(zip(p,p[1:])):
  m=tm.creation.cylinder(radius=1.55,segment=[a,b]);new['link'+str(j)]=(m.vertices,m.faces)
 return new
def prep(k,l):
 new=make(l);kit=stationary|new
 colors=lambda name:'ffae19' if name.startswith('L') and 'Daylight' in name else 'fff7e1' if 'Daylight' in name else '586577' if 'M3' in name else '293742'
 ray.D['lights']=mesh([(v,f,colors(n))for n,(v,f) in kit.items()])
 ray.scene=ray.static|{'lights':tri(*ray.D['lights'])}
 lamp=ray.scene['lights']
 if new:
  v,f=fuse(new.values());m=tm.Trimesh(v,f,process=False)
  print(k,'bounds',m.bounds)
  sc=tm.collision.CollisionManager()
  for j,n in enumerate('CEFG'):
   for kn,vv,ff,c in read('id72/r7/'+n):sc.add_object(n+kn,tm.Trimesh(vv,ff,process=False))
  print('camgap',sc.min_distance_single(m))
  pts=wire[((wire>=v.min(0)-12)&(wire<=v.max(0)+12)).all(1)]
  rng=np.random.default_rng(1)
  q=pts[rng.choice(len(pts),min(len(pts),3000),replace=False)]
  print('CPAP',len(pts),tm.proximity.closest_point(m,q)[1].min()if len(q)else '>12')
 for ck,(p,a,b,fl) in cfg.items():
  p=np.array(p);hit=[]
  for q in [grid,bed]:
   r=cast(lamp,np.broadcast_to(p,q.shape),q-p);hit.append(((r['primID']>=0)&(r['tfar']<1)).sum())
  print(k,ck,'blocked',*hit)
 camera=cfg['C'];p,a,b,fl=camera
 cc=(*axes(p,a,b),np.degrees(2*np.arctan(2.8/fl)))
 ray.scene['kit']=tri(*mesh([(v,f,col)for nm,v,f,col in camgroup if not nm.startswith('C ')])) if False else tri(*mesh([(v,f,col)for nm,v,f,col in read('id72/r7/C')[:7]+camgroup[36:]]))
 ray.D['kit']=mesh([(v,f,col)for nm,v,f,col in read('id72/r7/C')[:7]+camgroup[36:]])
 ray.render(cc,960,540).save(w/(k+'-camera.png'))
 ray.D['kit']=mesh([(v,f,c)for n,v,f,c in camgroup]);ray.scene['kit']=ray.static['kit']
 ray.scene.pop('head');ray.scene.pop('beam')
 ray.render(([-73,69,-161],[-390,182,-68],72),1152,660).save(w/(k+'-side.png'))
for k,l in zip('ABC',[270,158,0]):prep(k,l)
