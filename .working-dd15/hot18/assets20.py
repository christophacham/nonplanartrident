from hot20 import *
from functools import lru_cache
def front(k):return 'v20/front'+str(fps[k]) if fps[k] else '../flush'
def head(k):return [front(k) if j=='../flush' else (j+'_'+str(fps[k]) if j in ('stock32','stock33') and fps[k] else j) for j in fixed]+[mounted(k)]+ids20[k]+(fast[k] if k in fast else [])
@lru_cache(None)
def mesh20(i):
 if i.startswith('stock3') and '_' in i:
  a,h=i.split('_');return view(a).copy().apply_translation([0,0,float(h)])
 return view(i)
@lru_cache(None)
def shape20(i):
 if i.startswith('stock3') and '_' in i:
  a,h=i.split('_');return part(a).translate((0,0,float(h)))
 return part(i)
def col20(i):
 if i.startswith('v20/front'):return col('../flush')
 if i.startswith('v20/base'):return col('stock42')
 if i.startswith('stock3') and '_' in i:return col(i.split('_')[0])
 return cl20.get(i,col(i))
def minang(k,seq):
 def one(i):
  v=mesh20(i).vertices.copy();v-=np.array([dX[k],0,dZ[k]])
  r=np.linalg.norm(v[:,:2],axis=1)-.75
  th=np.rad2deg(np.arctan2(v[:,2],r));th[(r<.0001)|(v[:,2]<.003)]=90.
  n=th.argmin()
  return [round(float(th[n]),4),i,[round(float(f),4) for f in v[n]]]
 return min(map(one,seq))
def stats(k):
 a=tm.collision.CollisionManager()
 for i in ids20[k]:a.add_object(i,mesh20(i))
 p=min(float(mesh20(i).bounds[0,2]) for i in ids20[k])
 m=minang(k,ids20[k]);c=minang(k,head(k))
 print(k,'z',round(p,4),'hot',m[0],m[1],'total',c[0],c[1],flush=True)
 def distance(t):
  v,n=a.min_distance_single(mesh20(t),return_name=True)
  return [round(v,4),n]
 t=head(k);d={i:distance(i) for i in [front(k),'stock10','duct33','duct34',t[t.index('stock34')-2],'../s-1','../s1']}
 print(k,{i:r for i,r in d.items() if r[0]<1.8},flush=True)
 return dict(tip_z=p,hot=m,cone=c,gaps=d)
if __name__=='__main__':
 for k in sys.argv[1]:Path('v20/stat'+k+'.json').write_text(json.dumps(stats(k)))
