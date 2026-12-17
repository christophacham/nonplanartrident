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
   s+='#'if d<1.2 else 'x' if g<2.5 else '.' 
  print(y,s)
floor(range(226,281,2),range(320,366,2),-509,-525)
floor(range(160,217,2),range(208,309,3),-509,-526)
floor(range(26,67,2),range(66,124,2),-520,-537)
