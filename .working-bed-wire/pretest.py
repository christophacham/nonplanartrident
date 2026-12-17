from base import *
import fcl
def wrap(m):
 o=fcl.BVHModel();o.beginModel(len(m.faces),len(m.vertices));o.addSubModel(np.float64(m.vertices),np.int32(m.faces));o.endModel()
 return fcl.CollisionObject(o)
def dist(a,b):
 req=fcl.DistanceRequest(enable_nearest_points=True);res=fcl.DistanceResult()
 v=fcl.distance(a,b,req,res)
 return round(v,4),np.round(res.nearest_points[0],2)
def check():
 items=list(plateitems())
 bed=cq.importers.importStep(str(ROOT/'20 R2 magnetic lift.step')).val().Solids()
 stock=[(str(i),wrap(mesh(bed[i]))) for i in [3,4,5,7,8,9,14,15]]
 for i,(n,g,c) in enumerate(items):
  m=mesh(g);f=wrap(m)
  for j,h in stock:
   v,p=dist(f,h)
   if v<.01:
    print(i,n,j,v,p)
  stock.append((n,f))
if __name__=='__main__':check()
