from geometry import *
from functools import lru_cache
@lru_cache(None)
def study():return cq.importers.importStep('../Study/01 Bed motion.step').val().Solids()
def bbox(g):
 b=g.BoundingBox()
 return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],3)
if __name__=='__main__':
 for i in [43,44,16+37+36,16+74+36,16+74+32,16+37+34,5]:
  g=study()[i];print(i,bbox(g))
  for f in g.Faces():
   if f.geomType()=='CYLINDER' and f.Area()>8: print(f.Area().round() if False else round(f.Area()),bbox(f))
def cache():
 labs=[0,1,2,3,4,5,6,7,8,9]+[16+k*37+j for k in range(3) for j in range(27,37)]+list(range(127,136))
 for i in labs:
  study()[i].exportBrep('cache/%d.brep'%i)
@lru_cache(None)
def ref(i):return cq.Shape.importBrep('cache/%d.brep'%i)
