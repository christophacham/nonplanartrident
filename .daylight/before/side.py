from fit import *
import pickle,trimesh as tm
from trimesh.collision import CollisionManager
v,f=pickle.load(open('../.feed43/motion/corner/render.pkl','rb'))['beam'];v=v[:,:3]
print(v[v[:,0]<-379].max(0))
for x in range(-401,-376,2):
 q=v[(v[:,0]>=x)&(v[:,0]<x+2)]
 if len(q):print(x,q[:,2].max())
