from real import *
obj=load();src=pickle.load(open('../.working-loom/obs.pkl','rb'))
for n,(v,f)in pickle.load(open('../.working-wire-motion/newhead.pkl','rb')).items():
 src[n]=(v+[-195.004,153.251,-204.809],f)
for n,(v,f)in pickle.load(open('../.working-wire-motion/actual.pkl','rb')).items():
 if n.startswith(('1788','1958','cpap1','servo0','fan1','fan7')):src[n]=(v,f)
for k,m in obj.items():src[k]=m.vertices,m.faces
bb={k:(v.min(0),v.max(0))for k,(v,f)in src.items()}
def clip(k,p,sz):
 v,f=src[k]
 if len(f)<110:return tr.Trimesh(v,f,process=False)
 m=v[f]
 t=m[((m.min(1)<p+sz).all(1))&((m.max(1)>p-sz).all(1))].reshape(-1,3)
 if not len(t):return None
 return tr.Trimesh(t,np.arange(len(t)).reshape(-1,3),process=False)
def gap(k,p,sz):
 a=clip(k,p,sz);cm=CollisionManager();cm.add_object('end',a)
 dist=[]
 for n,(l,u) in bb.items():
  if n==k or np.any(l>p+sz)or np.any(u<p-sz)or n.startswith(('HX','TD','TLF')):continue
  b=clip(n,p,sz)
  if b is None:continue
  g=cm.min_distance_single(b);dist.append((round(g,3),n))
 return sorted(dist)
out={}
for k,p in rows.items():
 for m in (0,-1):
  q=np.array(p[m][:3])
  x=gap(k,q,4.5)
  out[k+'-'+str(abs(m))]=x[:3]
  if not len(x)or x[0][0]>.06:print('gap',k,m,x[:2],flush=True)
for k,o in obj.items():
 if not k.startswith(('Plug','MOCK'))or ' mark 'in k or ' ID panel' in k:continue
 q=o.bounds.mean(0)
 x=gap(k,q,np.max(o.extents)*.5+2)
 stock=[(d,n[:14])for d,n in x if n not in obj]
 joins=[(d,n)for d,n in x if n in rows and d<.07]
 print(k,stock[:1],joins,flush=True)
 out[k]=x[:20]
Path('ends.json').write_text(json.dumps(out))
