from setup import *
from scene import *
init("last")
p=np.vstack([detailed(o,.35) for k,o in R.items()if k[0] not in 'H']);h=np.load('h.npy')
from scipy.spatial import cKDTree
tree=cKDTree(p)
def floor(X,Y,z0,z1):
 print(X[0],X[-1],z0,z1)
 for y in Y:
  s=''
  for x in X:
   d=min(nearest([-x,y,z])[0]for z in np.arange(z0,z1-1,-2))
   g=np.min(tree.query([[-x,y,z]for z in range(z0,z1-1,-2)])[0])
   s+='#'if d<.73 else 'x' if g<2.5 else '.' 
  print(y,s)
#
#
#
floor(range(230,281,2),range(328,367,2),-526,-540)
floor(range(168,219,2),range(207,306,3),-528,-543)
floor(range(168,219,2),range(207,306,3),-510,-527)
