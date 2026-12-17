from info import *
from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
from OCP.Approx import Approx_ChordLength
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing
from OCP.Geom import Geom_BSplineSurface
from OCP.TColgp import TColgp_Array2OfPnt
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.gp import gp_Pnt
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from scipy.interpolate import PchipInterpolator,CubicSpline
def poly(x,y,z,w,b,h,v=0):
 # horizontal width goes from inboard shoulder toward outer lip
 a=np.deg2rad(v)
 return np.array([(x+i*np.cos(a),y+j,z-i*np.sin(a)) for i,j in [(-w/2+h,-b/2),(w/2-h,-b/2),(w/2,-b/2+h),(w/2,b/2-h),(w/2-h,b/2),(-w/2+h,b/2),(-w/2,b/2-h),(-w/2,-b/2+h)]])
def arr(L,tp):
 r=tp(1,len(L))
 for i,v in enumerate(L,1):r.SetValue(i,v)
 return r
def loft(p):
 # Each wall is a ruled cubic spline, C1 across stations.
 p=np.array(p)
 t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p.mean(axis=1),axis=0),axis=1))]
 D=CubicSpline(t,p,bc_type='natural')(t,1)
 a=[p[0]]
 for j,l in enumerate(np.diff(t)):
  a.extend([p[j]+D[j]*l/3,p[j+1]-D[j+1]*l/3,p[j+1]])
 a=np.array(a);n=len(p[0]);ss=BRepBuilderAPI_Sewing(.000001)
 uk=arr([0.,1.],TColStd_Array1OfReal);um=arr([2,2],TColStd_Array1OfInteger)
 vk=arr(t.tolist(),TColStd_Array1OfReal);vm=arr([4]+[3]*(len(t)-2)+[4],TColStd_Array1OfInteger)
 for i in range(n):
  pts=TColgp_Array2OfPnt(1,2,1,len(a))
  for j,row in enumerate(a):
   for k in [0,1]:pts.SetValue(k+1,j+1,gp_Pnt(*row[(i+k)%n]))
  surf=Geom_BSplineSurface(pts,uk,vk,um,vm,1,3)
  ss.Add(BRepBuilderAPI_MakeFace(surf,1e-7).Face())
 for cap in [p[0],p[-1]]:ss.Add(cq.Face.makeFromWires(cq.Wire.makePolygon([pt(v) for v in cap], close=True)).wrapped)
 ss.Perform()
 sh=cq.Shape.cast(ss.SewedShape()).Shells()
 assert len(sh)==1
 g=cq.Solid.makeSolid(sh[0])
 if g.Volume()<0:g=cq.Solid(g.wrapped.Reversed())
 assert g.isValid()
 return g
def octs(p):return loft([poly(*x) for x in p])
inletX=31.1
inletY=7.25
def arcpart():
 return cq.Edge.makeThreePointArc(pt((-12.25,18,166)),pt((-3.587942,18,162.412058)),pt((0,18,153.75)))
def trunk(r,z,l):
 return sweep([line((-l,18,166),(-12.25,18,166)),arcpart(),line((0,18,153.75),(0,18,z))],r).rotate((0,18,0),(0,18,1),-44)
