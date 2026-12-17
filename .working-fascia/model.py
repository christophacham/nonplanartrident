from layout import *
import math
from itertools import product
tilt=35
yo=-4.441
zo=-521
# Local coordinates. The upper glass edge is the t=0 datum, w is outward.
def seat(q):return q.rotate((0,0,0),(1,0,0),tilt).translate((0,yo,zo))
def plate(a,b,d,e,g,h):return seat(box(a,b,-e,-d,g,h))
def cutplane(pts,start,vec):
 w=c.Wire.makePolygon([start(x,y) for x,y in pts],close=True)
 return c.Solid.extrudeLinear(w,[],vec)
def across(x,X,pts):return cutplane(pts,lambda y,z:(x,y,z),(X-x,0,0))
def face(y,Y,pts):return cutplane(pts,lambda x,z:(x,y,z),(0,Y-y,0))
def strip(w,W,pts):return seat(cutplane(pts,lambda x,t:(x,-t,w),(0,0,W-w)))
def drill(x,y,z,Z,r):return c.Solid.makeCylinder(r,Z-z,(x,y,z))
def span(i,x,X):return sorted([i*x,i*X])
def build():
 old=c.Shape.importBrep('trimmed.brep')
 # Preserve top rail bridge, outer lugs and clip pads
 body=old.cut(box(-74,74,-12,4.5,-600,-516),box(-74,74,4,12,-600,-526)).clean()
 print('base',len(body.Solids()))
 add=[];cut=[];colors=[]
 for i in [-1,1]:
  cut.append(box(*span(i,159.8,165),8.4,12,-584,-574))
  cut.append(box(*span(i,93,126),-5.9,1.3,-590,-581.8))
  cut.extend([drill(i*86,0,-526,-518,1.65),drill(i*86,0,-525.5,-523,3.1)])
  # flush front face and small hidden returns
  add.append(box(*span(i,76,156),-10,-5.8,-581.08,-524.9))
  add.append(box(*span(i,76,79),-9,6,-581.4,-524.3))
  add.append(box(*span(i,152,156),-10,4,-581.5,-524.5))
  # main cheeks
  add.append(across(*span(i,76,79),[(-5,-525),(-8,-525),(-77.4,-573.6),(-72,-580),(-18,-583),(-5,-581)]))
  add.append(plate(*span(i,67.2,79),0,92,-4.5,-.7))
  add.append(plate(*span(i,72.25,79),0,92,-1,.45))
  # ribs
  add.append(plate(*span(i,47.85,55.85),4,87,-14.4,-10.4))
  for t in (20.23,71.23):
   cut.extend([seat(drill(i*51.85,-t,-15,-10,1.4)),seat(drill(i*51.85,-t,-15,-12.8,2.75))])
  # honeycomb, pointed apex, pitch 25
  for row in range(3):
   for x in ([93,118,143] if row==1 else [80.5,105.5,130.5,155.5]):
    z=-544.9554+(1-row)*21.650635
    u=10.85; v=u/math.sqrt(3)
    pts=[(i*(x+dx),z+dy) for dx,dy in [(0,2*v),(u,v),(u,-v),(0,-2*v),(-u,-v),(-u,v)]]
    tool=face(-12,-4,pts).intersect(box(*span(i,82.15,153.85),-13,-3,-578.7,-527.3))
    cut.append(tool)
  # clipped lower corners in the screen plane
  cut.append(strip(-24,3,[(i*x,t) for x,t in [(73.5,96.8),(81,89.3),(81,98),(73.5,98)]]))
  # Accent follows two sloped shoulders, then turns along the sill
  colors.append(strip(.44,1.05,[(i*x,y) for x,y in [(73.25,6),(76.7,10.5),(76.7,85),(73.25,88.45)]]))
  colors.append(face(-10.65,-9.98,[(i*x,z) for x,z in [(82,-583.1),(84.4,-580.7),(159,-580.7),(159,-583.1)]]))
 # clear left stacked USB plugs on both sides of the cheek
 cut.append(across(-81,-74,[(-43,-580),(-43,-553),(-33,-543),(1,-543),(1,-580)]))
 # lighten opposing cheek in the direction of the vent ribs
 for k in range(4):
  y=-18-11*k
  cut.append(across(74,81,[(y,-539-7.7*k),(y-6,-543.2-7.7*k),(y-11,-574.8),(y-5,-574.8)]))
 add.extend([plate(-78,78,0,6,-14.4,-.7),plate(-78,78,85,91.5,-11.7,-.7),plate(-79,79,91.35,95,-7.2,-.7),plate(-79,79,91.99,95,-1,.45)])
 colors.append(strip(.44,1.05,[(-76.7,88),(-72.6,92.3),(72.6,92.3),(76.7,88),(76.7,91.8),(74.3,94.2),(-74.3,94.2),(-76.7,91.8)]))
 # inner retainer bevel and lead-in
 body=body.fuse(*add).clean()
 print('full',len(body.Solids()),body.isValid())
 body=body.cut(*cut).clean()
 print('cuts',len(body.Solids()),body.isValid())
 from trunk import hood
 body=hood(body,colors)
 red=c.Compound.makeCompound(colors)
 whole=body.fuse(*colors).clean()
 show('new',whole)
 print('total',len(whole.Solids()),whole.isValid())
 for name,q in [('black',body.cut(red)),('red',red),('all',whole)]:
  q.exportBrep(name+'.brep');q.exportStl(name+'.stl',tolerance=.03,angularTolerance=.13)
 return whole
if __name__=='__main__':build()
