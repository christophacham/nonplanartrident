from real import *
obj=load();g=pickle.load(open('../.working-loom/obs.pkl','rb'))
for n,(v,f)in pickle.load(open('../.working-wire-motion/newhead.pkl','rb')).items():g[n]=(v+[-195.004,153.251,-204.809],f)
for n,(v,f)in pickle.load(open('../.working-wire-motion/actual.pkl','rb')).items():
 if n.startswith(('1788','1958','cpap1','servo0','fan1','fan7')):g[n]=(v,f)
for k,m in obj.items():
 if k not in rows:g[k]=m.vertices,m.faces
b={k:np.array([v.min(0),v.max(0)])for k,(v,f)in g.items()};bf={}
def local(k,p,r):
 v,f=g[k]
 if k not in bf:
  tmp=v[f];bf[k]=(tmp.min(1).T.copy(),tmp.max(1).T.copy())
 mn,mx=bf[k];mask=True
 for j in range(3):mask=mask&(mn[j]<p[j]+r)&(mx[j]>p[j]-r)
 t=v[f[mask]].reshape(-1,3)
 if not len(t):return None
 return tr.Trimesh(t,np.arange(len(t)).reshape(-1,3),process=False)
def check1(q,t,k,r=4):
 cm=CollisionManager();cm.add_object('end',t)
 result=[]
 for n,(mn,mx)in b.items():
  if k==n or n.startswith(('HX','TD','TLF'))or np.any(mn>q+r) or np.any(mx<q-r):continue
  m=local(n,q,r)
  if m is None:continue
  d=cm.min_distance_single(m);result.append((round(d,3),n))
 return sorted(result)
if __name__=='__main__':
 for k,m in obj.items():
  if k.startswith('Plug')or k.startswith('MOCK')and 'mark' not in k and 'panel' not in k:
   s=check1(m.bounds.mean(0),m,k,max(m.extents)*.5+4)
   print(k,s[:2],flush=True)
