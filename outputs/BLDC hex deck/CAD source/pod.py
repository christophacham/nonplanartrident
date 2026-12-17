"""Integrated fan control carrier. Coordinates in the print plane, in mm."""
from math import hypot
import cadquery as cq
xs=(-179.25,-138.25)
ys=(-118.35,-84.35)
seatz=36.9
def boss(x,y):
 # Same pad height and centres as 123 POD, M3 5x4 Voron inserts
 c=cq.Solid.makeCylinder(4.25,seatz-8-.3,(x,y,8))
 c=c.fuse(cq.Solid.makeCone(4.25,3.95,.3,(x,y,seatz-.3)))
 return c
def bore(x,y):
 pilot=cq.Solid.makeCylinder(2.2,5.5,(x,y,seatz-5.2))
 lead=cq.Solid.makeCone(2.2,2.6,.4,(x,y,seatz-.3))
 tap=cq.Solid.makeCylinder(1.75,4.0,(x,y,seatz-9))
 return pilot.fuse(lead,tap)
def rib(y):
 a=cq.Solid.makeBox(41,2.4,24,(xs[0],y-1.2,8))
 # Two self-supporting apertures between each pair of columns
 for x in (-166.5,-151):
  outline=[(-6.15,-3.5),(-1.65,-8),(1.65,-8),(6.15,-3.5),(6.15,3.5),(1.65,8),(-1.65,8),(-6.15,3.5)]
  wire=cq.Wire.makePolygon([(x+u,y-2,20+v) for u,v in outline],close=True)
  a=a.cut(cq.Solid.extrudeLinear(wire,[],(0,4,0)))
 return a
def pod():
 base=cq.Workplane('XY',origin=(-155.75,-98.75,3)).box(55.5,49.5,5,centered=(True,True,False)).edges('|Z').fillet(4.5).val()
 parts=[boss(x,y) for x in xs for y in ys]+[rib(y) for y in ys]
 s=base.fuse(*parts).clean().cut(*[bore(x,y) for x in xs for y in ys]).clean()
 assert s.isValid() and len(s.Solids())==1
 return s.Solids()[0]
def joint(layer,controller,limit,normal,gap):
 # Wrap the front joint around the pod, offset 0.125 mm each side normal to the cut
 low=-125.25
 x0,x1=-130.,-118.5
 d=gap if controller else -gap
 delta=-d*(normal-low)/(hypot(x1-x0,normal-low)+x1-x0)
 yfar=220 if controller else -220
 pts=[(-220,low+d),(x0+delta,low+d),(x1+delta,normal+d),(limit,normal+d),(limit,yfar),(-220,yfar)]
 return cq.Workplane('XY',origin=(0,0,4 if layer else -2)).polyline(pts).close().extrude(46 if layer else 6).val()

def seating(s,clips=True):
 # The reference places the relay at z16.954 and the RS-25 at 17.95.
 # Face just the original six seating surfaces. No hole or side clamp moves.
 cutters=[]
 for x,y in [(-116.75,124.5),(-68,124.5)]:
  cutters.append(cq.Solid.makeBox(13,13,1,(x-6.5,y-6.5,16.94)))
 for x in (48,108):
  for y in (-116,-151):
   cutters.append(cq.Solid.makeBox(15.2,15.2,1,(x-7.6,y-7.6,17.94)))
 if clips:
  # Local 0.2 mm relief on the six clip tabs from the electronics side.
  for side,c in [('rear',-112.1),('front',112.1),('front',-112.9),('right',-132.1),('left',-132.1),('left',147.1)]:
   x,y,dx,dy={'rear':(c,182,8,14),'front':(c,-182,8,14),'left':(-182,c,14,8),'right':(182,c,14,8)}[side]
   tool=cq.Workplane('XY',origin=(x,y,2.8)).box(dx,dy,2,centered=(True,True,False)).edges('|Z').fillet(1.2).val()
   cutters.append(tool)
 return s.cut(*cutters).clean()
