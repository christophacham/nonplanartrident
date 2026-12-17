from base import *
from scipy.spatial import cKDTree
import base
from functools import lru_cache
orig=base.tube
seq=[]
def listen(p,r):
 ed=bends(p,r)
 v=np.vstack([[e.positionAt(t).toTuple() for t in np.linspace(0,1,max(2,int(e.Length()*16)))]for e in ed])
 seq.append((r,v))
 return orig(p,r)
base.tube=listen
a=list(plateitems())
for i,(r,v) in enumerate(seq):
 for j,(s,w) in enumerate(seq[:i]):
  dis,ind=cKDTree(w).query(v)
  if min(dis)<r+s+.12:
   k=np.argmin(dis)
   print(i,j,'gap',round(dis[k]-r-s,2),v[k].round(2),w[ind[k]].round(2))
 r=v[(v[:,0]>-262.98)&(v[:,0]<-242.9)&(v[:,1]>266.85)&(v[:,1]<283.15)]
 if len(r):print('saddle',i,r.min(0).round(2),r.max(0).round(2))
