from loops import *
import pickle
def obj(o):
 v,f=o.tessellate(.024,.145)
 return tr.Trimesh([q.toTuple() for q in v],f,process=False)
def load():
 global src,names,lim
 src=pickle.load(open('obs.pkl','rb'))
 names=list(src)
 lim=np.array([[v.min(0),v.max(0)]for v,f in src.values()])
cached={}
def check(a):
 lo=a.bounds[0]-.11;hi=a.bounds[1]+.11
 c=tr.collision.CollisionManager();c.add_object('item',a)
 hits=[]
 for i in np.nonzero(np.all(lim[:,0]<a.bounds[1]+.1,1)&np.all(lim[:,1]>a.bounds[0]-.1,1))[0]:
  n=names[i];v,f=src[n]
  if len(f)>800:
   if i not in cached:
    vv=v[f];cached[i]=(vv.min(1).T.copy(),vv.max(1).T.copy())
   mi,ma=cached[i]
   filt=(mi[0]<hi[0])&(ma[0]>lo[0])&(mi[1]<hi[1])&(ma[1]>lo[1])&(mi[2]<hi[2])&(ma[2]>lo[2])
   if not filt.any():continue
   vv=v[f[filt]].reshape(-1,3);o=tr.Trimesh(vv,np.arange(len(vv)).reshape((-1,3)),process=False)
  else:o=tr.Trimesh(v,f,process=False)
  if c.in_collision_single(o):hits.append(n[:16])
 return hits
def wirecm(ass):
 cm=tr.collision.CollisionManager()
 for k,a,c,g in ass:cm.add_object(k.split()[0],obj(a))
 return cm
def pairs3(ass):
 cm=wirecm(ass)
 return sorted(cm.in_collision_internal(return_names=True)[1])
def select(name):
 all=json.load(open(name));l={}
 for q in all:
  i=q['i']
  if i not in l or len(q['w'])>len(l[i]['w']):l[i]=q
 return l
if __name__=='__main__':
 init(sys.argv[1])
 ass=makecables()
 print('crosses',pairs3(ass),flush=True)
 cm=wirecm(ass);load()
 for (k,b,c,g),_ in special():
  hit,p=cm.in_collision_single(obj(b),return_names=True)
  print('restraint',k,sorted(p),check(obj(b)),flush=True)
 for i,q in select(sys.argv[2]).items():
  b=drawn(i,q['h'])
  hit,n=cm.in_collision_single(obj(b),return_names=True)
  p=check(obj(b))
  if p or hit:print('omit',i,' '.join(q['w']),p,sorted(n),flush=True)
