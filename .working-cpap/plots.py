from setup import *
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.collections import LineCollection
from functools import lru_cache
@lru_cache(None)
def M(n):
 if str(n)[:4]=='duct':return tm.load(n+'.stl')
 return mesh(read('31_'+str(n) if type(n)==int else n))
def slice(ax,m,ia,v,ib,ic,c):
 p=np.zeros(3);p[ia]=v
 lines=tm.intersections.mesh_plane(m, np.eye(3)[ia],p)
 if len(lines):ax.add_collection(LineCollection(lines[:,:,[ib,ic]],colors=c,linewidths=1))
def sty(ax,r):
 ax.axis('equal');ax.set_aspect('equal',adjustable='box');ax.set_xlim(*r[:2]);ax.set_ylim(*r[2:]);ax.tick_params(labelsize=7);ax.grid(True,alpha=.25)
if __name__=='__main__':
 fig,A=plt.subplots(2,3,figsize=(12,7.7))
 for ax,n,i,fan in [(A[0],33,-1,7),(A[1],34,1,3)]:
  for a,(x,r) in zip(ax,[(24.5,(-32,16,9,77)),(29.94,(-32,16,9,77)),(44.6,(-32,16,10,45))]):
   for k,col in [('duct'+str(n),'#191f35'),(fan,'#d03b00'),(4,'#004afa'),(50,'#40500a')]:
    if x<40:slice(a,M(k),0,i*x,1,2,col)
    else:slice(a,M(k).copy().apply_scale([i,1,1]),2,x,1,0,col)
   sty(a,r)
 plt.tight_layout();plt.savefig('slots.png',dpi=111)
 fig,A=plt.subplots(2,4,figsize=(14,6))
 for a,z in zip(A.ravel(),[60,71,76,84,94,103,125,144]):
  for k,col in [(56,'#8729dc'),(35,'#008888'),(34,'#80aabb'),(50,'r'),(4,'#004afa'),('duct33','k'),('duct34','k'),(58,'g'),(44,'#df4920')]:
   slice(a,M(k),2,z,0,1,col)
  sty(a,(-42,42,-35,65));a.set_title(str(z))
 plt.tight_layout();plt.savefig('top.png',dpi=100)
