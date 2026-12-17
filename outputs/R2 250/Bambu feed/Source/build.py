from pathlib import Path
import cadquery as cq,numpy as np
from numpy.linalg import norm
from math import sin,cos,pi,sqrt,atan2,acos
from OCP.Geom import Geom_BSplineCurve
from OCP.TColgp import TColgp_Array1OfPnt
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge
from OCP.gp import gp_Pnt
from scipy.optimize import brentq
from scipy.interpolate import BSpline
root=Path(__file__).resolve().parent
VEC=cq.Vector
X=np.array((1.,0.,0.));Y=np.roll(X,1);Z=np.roll(X,2)
def port(y):return np.array([-195.41897+(y-417.1)*.10091/.9949,y,-54.779])
A=port(399.)
V=port(398.)-A;V/=norm(V)
O=np.array([-195.004,153.251,-204.809])
seat=O+[.0000041,-.0000006,134.70]
B=seat+15.30*Z
G=np.array([75.16253,316.98175,-4.10])
D=np.array([0,cos(pi/9),-sin(pi/9)])
E=G-12*D/D[1];F=G+12*D/D[1]
end=port(410.5)
def fixed(b):
 mid=np.array([-113.24,b,end[2]])
 return np.array([[F,F+102.99*D,mid+58.28*X,mid],[mid,mid-44.02*X,end-41.60*V,end]])
def bspline(p):
 n=len(p)
 pts=TColgp_Array1OfPnt(1,n)
 for i,a in enumerate(p):pts.SetValue(i+1,gp_Pnt(*a))
 kk=TColStd_Array1OfReal(1,n-2);mm=TColStd_Array1OfInteger(1,n-2)
 for j in range(n-2):kk.SetValue(j+1,float(j));mm.SetValue(j+1,4 if j==0 or j==n-3 else 1)
 return cq.Edge(BRepBuilderAPI_MakeEdge(Geom_BSplineCurve(pts,kk,mm,3,False)).Edge())
def circle(p,r,v):return cq.Wire.makeCircle(r,VEC(*p),VEC(*v))
def sweep(ed,r,ir=0):
 p,v=ed[0].startPoint(),ed[0].tangentAt(0)
 w=cq.Wire.assembleEdges(ed)
 return cq.Solid.sweep(cq.Wire.makeCircle(r,p,v),[cq.Wire.makeCircle(ir,p,v)] if ir else [],w,True,False,transitionMode='transformed')
def line(a,b):return cq.Edge.makeLine(VEC(*a),VEC(*b))
def bez(p):return cq.Edge.makeBezier([VEC(*v) for v in p])
def cylinder(r,p,d,l):return cq.Solid.makeCylinder(r,l,VEC(*p),VEC(*d))
def rev(w):return w.close().revolve(360,(0,0),(1,0)).val()
def cyl(ri,ro,a,b):return cylinder(ro,H+a*X,X,b-a).cut(cylinder(ri,H+a*X,X,b-a))
def roundrect(x,y,z,w,h,l,r):
 return cq.Workplane('YZ',origin=(x,y,z)).rect(w,h).extrude(l).edges('|X').fillet(r).val().translate(tuple(H))
H=np.array([75.16253-8*1.78,136.54062353,.95127451-27.5])
# Ø200 outside, 67 width and Ø55 bore. Simplified web, lock and hub.
def flange():
 w=cq.Workplane('XY').moveTo(.01,27.5).lineTo(32.55,27.5).threePointArc((33.222,27.778),(33.5,28.45)).lineTo(33.5,30).lineTo(32.0,30).lineTo(32.0,39).lineTo(32.95,39).lineTo(32.95,41.3).lineTo(32,41.3).lineTo(32,96.2).lineTo(33.5,96.2).lineTo(33.5,99.2).threePointArc((33.266,99.766),(32.7,100)).lineTo(30.7,100).threePointArc((30.205,99.795),(30,99.3)).lineTo(30,41.15).lineTo(.01,41.15).lineTo(.01,39.3).lineTo(30,39.3).lineTo(30,29.55).lineTo(.01,29.55)
 basic=rev(w).translate(tuple(H))
 tools=[]
 for j,(rad,n) in enumerate([(47.5,28),(57.,34),(66.5,40),(76.,46),(85.5,52)]):
  for i in range(n):
   a=2*pi*(i+.5*(j%2))/n
   u,v=rad*cos(a),rad*sin(a)
   if (abs(u)<18.5 and v>35) or (abs(v)<9 and u>44) or (abs(u)<22 and v<-40):continue
   tools.append(cylinder(3.65,H+29*X+Y*u+Z*v,X,5.2))
 for i in range(8):
  a=2*pi*(i+.5)/8
  for delta in [-.027,.027]:
   tools.append(cylinder(1.32,H+29*X+93.5*(cos(a+delta)*Y+sin(a+delta)*Z),X,6))
 for i in range(12):
  a=2*pi*i/12
  tools.append(cylinder(3.3,H+29*X+34.4*(cos(a)*Y+sin(a)*Z),X,5))
 for j in range(6):
  tools.append(roundrect(31.56,48+7.8*j,0,1.25,9 if j%2==0 else 5,2,.54))
 return basic.cut(*tools,roundrect(31.56,0,68,27,45,2,2.3),roundrect(31.56,0,-68,31,43,2,2.3))
R=86.50
def refill():
 # Outer layer represented by individual round crests, plus one turn leading to the strand.
 w=cq.Workplane('XY').moveTo(-29.37,43.55).lineTo(-29.37,R-.95)
 for i in range(-16,17):
  x=i*1.78
  if i!=8:w=w.lineTo(x-.87,R).threePointArc((x,R+.87),(x+.87,R))
  else:w=w.lineTo(x-.89,R-.95).lineTo(x+.89,R-.95)
 w=w.lineTo(29.37,R-.95).lineTo(29.37,43.55)
 return rev(w).translate(tuple(H))
def label():
 return roundrect(31.58,0,68,26.4,44.4,.31,2.15)
def takeoff():
 vec=E-H;a=atan2(vec[2],vec[1])+acos(R/norm(vec[1:]))
 def roll(t):return H+X*(8*1.78)+R*(cos(a+t)*Y+sin(a+t)*Z)
 r=roll(0)
 turn=cq.Edge.makeThreePointArc(*[VEC(*roll(t))for t in (pi*1.8,pi*.9,0)])
 # Relax into the first 20 degree guide on tangent.
 u=(r-H-8*1.78*X)/R
 return [turn,bez([r,r+np.cross(u,X)*66,E-D*40,E])]
def makefeed():
 q=np.load(root/'loop.npy').copy()
 q[:2]+=B-q[0]
 def route(b):
  j,k=fixed(b)
  return [line(E,F),bez(j),bez(k),line(end,A),bspline(q[::-1]),line(B,seat)]
 def length(b):return sum(e.Length() for e in route(b))
 b=brentq(lambda v:length(v)-910,474,490)
 ed=route(b)
 print('overall',length(b),'height Y',b,'components',[e.Length() for e in ed],flush=True)
 print('takeoff',takeoff()[1].Length(),'strand',flush=True)
 np.savez(root/'layout.npz',outer=fixed(b),flex=q,tip=seat,G=G,E=E,H=H,end=end)
 # The installed DD head includes a short filament model up to local z=153.
 fil=ed[:-2]+[bspline(q[::-1]).trim(0,bspline(q[::-1]).paramAt(1.-2.40/ed[-2].Length()))]
 stock=sweep(takeoff()+fil,.875)
 # Square end at the existing flat filament reference with 0.02 mm display clearance.
 stop=cq.Solid.makeBox(5.,5.,5.,VEC(*(O+np.array([-2.5,-2.5,148.02]))))
 return sweep(ed,2,1.25),stock.cut(stop)
def store(n,g):
 print(n,len(g.Solids()),g.isValid(),round(g.Volume(),2),flush=True);assert g.isValid() and len(g.Solids())==1
 g.exportBrep(str(root/(n+'.brep')))
def spool():
 g=flange()
 store('flange',g);store('back',g.mirror('YZ',tuple(H)))
 store('refill',refill());store('core',cyl(41.27,43.5,-29.9,29.9))
 store('label',label())
def tube():
 a,b=makefeed()
 store('ptfe',a);store('material',b)
names=['Bambu Lab 1 kg - outer flange','Bambu Lab 1 kg - inner flange','Refill centre','1 kg PLA - wound pack','Identification panel','PTFE 4 x 2.5 - continuous 910 mm','1.75 filament - payout to extruder']
keys=['flange','back','core','refill','label','ptfe','material']
colors=['EBEBE6','EBEBE6','AE8C60','C91625','343C44','4DCBC7','D51725']
def assemble():
 a=cq.Assembly(name='43 Bambu 1 kg and PTFE')
 for j,(name,key,color) in enumerate(zip(names,keys,colors)):
  g=cq.Shape.importBrep(str(root/(key+'.brep')))
  a.add(g.Solids()[0],name='%02d '%(j+1)+name,color=cq.Color(*[v/255 for v in bytes.fromhex(color)]))
 a.export(str(root/'43 Bambu 1 kg and PTFE.step'))

def snap():
 # local print plane XY, large jaw around the Ø19 rib crest, small jaw outward.
 half=2.8
 def c(y,r):return cylinder(r,np.array([0.,y,-half]),Z,2*half)
 def box(x,y0,y1):
  return cq.Workplane('XY').center(0,(y0+y1)/2).box(x,y1-y0,8).val()
 bridge=cq.Workplane().center(0,11.5).box(7.6,6.,2*half).val()
 body=c(0,11.55).fuse(c(14.8,4.23),bridge).clean()
 # round the neck and profile transitions before opening the circular seats
 def vert(e):return e.geomType()=='LINE' and abs(e.Length()-5.6)<1.e-4
 es=[e for e in body.Edges() if vert(e) and e.Center().y>9 and abs(e.Center().x)<4]
 body=body.fillet(1.1,es)
 shape=body.cut(c(0,9.86),c(14.8,2.46),box(16.5,-18,0),box(3.44,14.8,22)).clean()
 shape=shape.fillet(.50,[e for e in shape.Edges() if vert(e)])
 # rounded edges at both faces of the open slots
 shape=shape.fillet(.33,[e for e in shape.Edges() if abs(abs(e.Center().z)-half)<.00001])
 return shape.Solids()[0]
def pose(t,ctr,p):
 d=p-ctr;d-=t*(d@t);d/=norm(d);x=np.cross(d,t)
 plane=cq.Plane(origin=VEC(*ctr),xDir=VEC(*x),normal=VEC(*t))
 return plane.location
def guides():
 b=snap()
 u=np.load(root/'stations.npz')
 for j in range(2):
  store('clip'+str(j+1),b.moved(pose(u['tang'][j],u['ring'][j],u['cp'][j])))
 clip=b.translate((0,0,2.8))
 cq.exporters.export(clip,str(root/'PTFE snap guide - print 2.step'))
 clip.exportStl(str(root/'PTFE snap guide - print 2.stl'),.007,.07,relative=False)
names+=['PTFE sliding guide A - 120 mm','PTFE sliding guide B - 212 mm']
keys+=['clip1','clip2'];colors+=['DC2028','DC2028']
if __name__=='__main__':
 import sys
 for arg in sys.argv[1:] or ['spool','tube','guides','assemble']:globals()[arg]()
