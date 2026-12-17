from shell import *
from scipy.spatial import cKDTree
def walls(k):
 a=read(home/('pass'+k));g=read(home/('rough'+k));rng=np.random.default_rng(8419)
 v=mesh(g)
 far=v.sample(560000)
 q=mesh(a).sample(70000)
 # distance using optimized closest triangle queries on Delaunay nearest sampling
 q=q[(q[:,2]>16.2)&(q[:,2]<96)]
 t=cKDTree(far).query(q)[0]
 print('total',len(q))
 for z1,z2 in [(16,19),(19,24),(24,35),(60,68),(68,74),(74,80),(80,89),(89,96)]:
  ids=np.where((q[:,2]>z1)&(q[:,2]<z2))[0]
  bad=ids[t[ids]<1.19];i=ids[t[ids].argmin()]
  print(z1,z2,round(t[i],2),q[i].round(2),len(bad),np.round([q[bad].min(0),q[bad].max(0)],2) if len(bad) else '')
if __name__=='__main__':walls(sys.argv[1])
