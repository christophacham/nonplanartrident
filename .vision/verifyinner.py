from study import *
from internal import config,bars,axes
import trimesh as tm
from trimesh.collision import CollisionManager
def verify():
 rec=pickle.load(open('inner.pkl','rb'))
 new=CollisionManager();objs={}
 for k,v,f,c in rec:
  m=tm.Trimesh(v,f,process=False)
  new.add_object(k,m);objs[k]=m
 a,b=new.in_collision_internal(return_names=True);print('contacts',len(b),sorted(b),flush=True)
 v,f=D['fixed'];mesh=tm.Trimesh(v[:,:3],f,process=False)
 print('frame',new.in_collision_single(mesh,return_names=True),flush=True)
 # conservative slider envelopes along every motion point incl front
 for k,m in objs.items():
  if 'cradle' in k:print(k,m.bounds.round(3))
 for grp in ['head','beam']:
  v,f=D[grp];v=v[:,:3]
  hits=[]
  for k,m in objs.items():
   l,u=m.bounds;lo=v.min(0)+[-125 if grp=='head'else 0,-122.451,0];hi=v.max(0)+[125 if grp=='head'else 0,127.549,0]
   sep=np.maximum(lo-u,l-hi)
   if sep.max()<4:
    msk=(v[:,2]>=l[2]-5)&(v[:,2]<=u[2]+5)
    v2=v[msk]
    if len(v2):
     lo=v2.min(0)+[-125 if grp=='head'else 0,-122.451,0];hi=v2.max(0)+[125 if grp=='head'else 0,127.549,0]
     sep=np.maximum(lo-u,l-hi)
     if sep.max()<4:hits.append((k,float(sep.max())))
  print(grp,'broad risk',hits,flush=True)
 V=np.load('loopcloud.npy')
 for k,m in objs.items():
  lo,hi=m.bounds
  ok=(V[:,:3]>lo-35).all(1)&(V[:,:3]<hi+35).all(1)
  if not ok.any():continue
  p=V[ok,:3];r=V[ok,3]
  ds=np.linalg.norm(np.maximum(np.maximum(lo-p,p-hi),0),axis=1)-r
  j=ds.argmin()
  if ds[j]<6: print(k,'loop margin',round(ds[j],2),p[j],r[j])
if __name__=='__main__':verify()
