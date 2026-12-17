from readbay import *
import trimesh as tr
import shapely as sh
for i in [2,3]:
 m=tr.load('sideLive%d.stl'%i)
 sx=1 if i==2 else -1
 x=m.bounds[int(i==2),0]
 for a in [132.5,182.5,207.5,257.5]:
  for b in [-526.9218,-576.9218]:
   y=a+(.375 if i==3 else 0)
   q=m.ray.intersects_location(np.array([[x+sx*2,y+2.7,b]]),np.array([[-sx,0,0]]),multiple_hits=True)[0]
   d=np.sort((x-q[:,0])*sx)
   print(i,y,b,np.round(d,5))
   assert np.allclose(d[:2],[0,1.8],atol=.005)
