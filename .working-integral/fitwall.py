from body import *
from scipy.spatial import cKDTree
from scipy.ndimage import label
import numpy as np
def check(k):
 g=read(home/('rough'+k));a=read(home/('pass'+k))
 q=mesh(a);r=mesh(g)
 cloud=q.sample(40000);p=cloud[(cloud[:,2]>13.6)&(cloud[:,2]<95.95)]
 tree=cKDTree(r.sample(400000))
 dis,ind=tree.query(p)
 for u,v in [(14,23),(23,68),(68,83),(83,96)]:
  j=np.where((p[:,2]>u)&(p[:,2]<v))[0];i=j[dis[j].argmin()]
  print(u,v,p[i].round(2),round(dis[i],3),len(j[dis[j]<1.13]),flush=True)
 t=tm.load(home/('shell'+k+'.stl'))
 v=t.vertices;rr=np.linalg.norm(v[:,:2],axis=1)-.75
 print('cone',np.degrees(np.arctan2(v[:,2]+.64,rr)).min())
if __name__=='__main__':check(sys.argv[1])
