from corrugate import *
from OCP.GC import GC_MakeArcOfCircle
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge
def biarc(e):
 p,q,t,v=[np.array(x.toTuple()) for x in [e.startPoint(),e.endPoint(),e.tangentAt(0),e.tangentAt(1)]]
 f=q-p
 m=f@(t+v);a=(f@f)/(m+np.sqrt(m*m+2*(1-t@v)*(f@f)));j=(p+q+a*(t-v))*.5
 def curved(a,dir,b):
  f=GC_MakeArcOfCircle(pt(a).toPnt(),pt(dir).wrapped,pt(b).toPnt()).Value()
  return cq.Edge(BRepBuilderAPI_MakeEdge(f).Edge())
 u1=curved(p,t,j);u2=curved(q,-v,j)
 r2=arc(j,u2.positionAt(.5).toTuple(),q)
 print('segments',u1.Length(),r2.Length(),u1.Length()+r2.Length(),'radii',u1.radius(),r2.radius(),flush=True)
 return [u1,r2]
