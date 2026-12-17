from concept import *
def wire(path,ds):
 v=np.array(path,float);edges=[];last=v[0]
 for j in range(1,len(v)-1):
  p=v[j];a=v[j-1]-p;b=v[j+1]-p;a/=np.linalg.norm(a);b/=np.linalg.norm(b)
  r=ds[j-1]
  assert abs(a@b)<.00001
  u=p+r*a;w=p+r*b;mid=p+(a+b)*r*(1-1/sqrt(2))
  assert (last-u)@a>-.00001,(last,u,a)
  if np.linalg.norm(last-u)>.0001:edges.append(cq.Edge.makeLine(tuple(last),tuple(u)))
  edges.append(cq.Edge.makeThreePointArc(tuple(u),tuple(mid),tuple(w)));last=w
 edges.append(cq.Edge.makeLine(tuple(last),tuple(v[-1])))
 return cq.Wire.assembleEdges(edges),tuple(v[0]),tuple(v[1]-v[0])
def bundle(path,ds,r=1.6):
 c,p,d=wire(path,ds)
 s=cq.Solid.sweep(cq.Wire.makeCircle(r,cq.Vector(*p),cq.Vector(*d)),[],c,True,False)
 return s,c.Length()
