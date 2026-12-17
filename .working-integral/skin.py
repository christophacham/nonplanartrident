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
def upper():
 # arch independent of lower tips
 return octs([(31.1,7.25,99,10.45,10.45,2.2,0),(31.1,7.25,109,10.45,10.45,2.2,0),(30.6,8.0,118,10.5,10.8,2.4,-3),(28,11.2,131.2,10.9,11,2.7,-18),(23,15.35,140.2,11,11.3,2.7,-38),(15.0,17.55,145.9,11,11.3,2.7,-57),(7,18,150.2,11.3,11.5,2.7,-59),(1,18,153.7,11.3,11.5,2.7,-54)])
def arcpart():
 return cq.Edge.makeThreePointArc(pt((-12.25,18,166)),pt((-3.587942,18,162.412058)),pt((0,18,153.75)))
def trunk(r,z,l):
 return sweep([line((-l,18,166),(-12.25,18,166)),arcpart(),line((0,18,153.75),(0,18,z))],r).rotate((0,18,0),(0,18,1),-44)
def capAir():
 leg=upper()
 return trunk(9.55,149,35).fuse(leg,leg.mirror('YZ'),tol=.00001)
# Lip centre x,z, exit width and depth, lateral distribution, pitch, partition spread
specs={
 'A':(19.85,13.8,4.4,21.0,-1.7,53,0.60),
 'B':(19.55,13.6,3.65,19.6,-2.55,56,0.34),
 'C':(19.35,13.6,3.95,22.8,-.65,57,0.42),
 'D':(19.95,13.75,4.15,20.5,.10,51,0.72)}
def path(k,t=0):
 x,z,w,b,y,tilt,spread=specs[k]
 return [(x,y,z,w+2*t,b+2*t,.58+.52*t,tilt),
 (x+3.3,y-.59,z+2.36,w+1.4+2*t,b+1.4+2*t,.77+.48*t,tilt-6),
 (25.13,-2.65,19.73,7.0+2*t,24.7+2*t,1.40+.5*t,23),
 (25.91,-3.55,24.65,9.2+2*t,27.0+2*t,1.9+.65*t,5),
 (26.15,-4.15,32,9.95+2*t,26.6+2*t,1.95+.6*t,0),
 (26.35,-3.55,44,10.6+2*t,24.5+2*t,2.38+.54*t,0),
 (27.4,-1.85,56,11.5+2*t,20.5+2*t,2.5+.45*t,0),
 (29.53,2.6,65,11.5+2*t,15.25+2*t,2.55+.47*t,0),
 (31.23,6.61,74,9.35+2*t,11.25+2*t,1.91+.55*t,0),
 (31.75,7.3,81,9.2+2*t,10.8+2*t,1.95+.55*t,0),
 (31.62,7.35,88,9.55+2*t,10.8+2*t,2+.5*t,0),
 (31.1,7.25,97,10.45+2*t,10.45+2*t,2.2+.5*t,0),
 (31.1,7.25,103,10.45+2*t,10.45+2*t,2.2+.5*t,0)]
def vane(k,s,h=.0):
 p=path(k)
 X0,z,w,b,y,ang,spread=specs[k]
 q=[]
 for i,(x,Y0,Z0,W,B,H,A) in enumerate(p[:6]):
  t=np.deg2rad(A);r=np.array([np.cos(t),0,-np.sin(t)])
  f=[y+s*spread*b/2,y-.59+s*(spread*b/2+.11),-2.65+s*4.37,-3.55+s*4.56,-4.15+s*4.69,-3.55+s*4.26][i]
  if i==5:x,Y0,Z0=26.25,-4.,36
  d=np.array([x,f,Z0]);a=np.array([0,.53 if i!=5 else .41,0])
  q.append([d+u*(W/2+.9)*r+j*a for u,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
 q.insert(0,np.array(q[0])+np.array([-1,0,-.72]))
 return loft(q)
def air(k):
 g=octs(path(k));vv=[vane(k,s) for s in (-1,1)]
 return g.cut(*vv,tol=1e-6)
if __name__=='__main__':
 for k in sys.argv[1:]:
  try:
   g=capAir() if k=='upper' else air(k)
   print(k,g.isValid(),len(g.Solids()),bounds(g),g.Volume(),flush=True)
   assert g.isValid() and len(g.Solids())==1
   save(g,home/('pass'+k))
   g.exportStl(str(home/'cfd'/(k+'.stl')),tolerance=.025,angularTolerance=.12,relative=False)
  except Exception as err:
   import traceback;traceback.print_exc()
