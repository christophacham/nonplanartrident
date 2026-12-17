from lower import *
from OCP.gp import gp_Trsf,gp_Ax3,gp_Dir,gp_Pnt
def one(e,k):
 xyz=e.startPoint();d=e.tangentAt(0)
 dx=(e.endPoint()-xyz);n=d.cross(dx).normalized()
 p=cq.Plane(origin=xyz,xDir=d,normal=n)
 pe=arc((0,0,0),p.toLocalCoords(e.positionAt(.5)).toTuple(),p.toLocalCoords(e.endPoint()).toTuple())
 print(pe.tangentAt(0),pe.startPoint(),pe.radius())
 g=rib([pe],pe.Length()/k)
 return g.moved(p.location)
save(rib(h[:-1]),'ribs_upper')
a,b=biarc(h[-1])
a=one(a,20);b=one(b,20)
print('shapes',a.isValid(),b.isValid())
if a.isValid() and b.isValid():
 z=read('ribs_upper').fuse(a).fuse(b)
 print('fusion',z.isValid(),len(z.Solids()))
 if len(z.Solids())==1 and z.isValid():save(z,'ribs3')
