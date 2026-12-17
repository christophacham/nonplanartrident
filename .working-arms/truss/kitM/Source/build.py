"""Trident R2 250 four-wall bed lift. Generate the three arms and cap with CadQuery 2.8.
All dimensions are millimeters. X points along the guide rods and Z points up.
The zero of each arm is its ball center at level. STEP and STL output is oriented flat.
"""
import numpy as np,math
from math import cos,sin,pi
ANG=math.atan2(85.,120.)
C,S=cos(ANG),sin(ANG)
def tolocal(x,y):return x*C+y*S,-x*S+y*C
def nut(r):return (-82.2,0) if r else tolocal(-43,-34.8)
def plan(r,f=0):
 if r:
  return [(-124.05,-20.0003),(-101.7,-20.0003),(-97.6,-11.2),(-97.6,12),(-93,16.9+f),(-73,18.9+f),(-29,18.25+f),(20,15.0),(47.35,15.),(47.35,-15.),(23,-15.),(-34,-18.6-f),(-64,-21.3-f),(-87,-32.4),(-124.05,-32.4)]
 return [tolocal(-84.9,-50.8),tolocal(-84.9,-36.8-f),(-74,8.7+f),(-63,17.8+f),(-39,19.1+f),(20,15.),(47.35,15.),(47.35,-15.),(22,-15.),(-29,-18.-f),(-46,-20.-f),tolocal(-33.0,-50.8)]
def roof(r):return [(-130,11.4 if r else 11.6),(-90,13.6 if r else 11.6),(-61,13.6 if r else 12.),(-36,11.7),(38,-1.65),(49,-1.65)]
import cadquery as cq,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
TIP=47.35
def box(a,b,c,d,e,f):return cq.Solid.makeBox(b-a,d-c,f-e,(a,c,e))
def cyl(p,d,r,l):return cq.Solid.makeCylinder(r,l,p,d)
def ax(a,b,y,z,r):return cyl((a,y,z),(1,0,0),r,b-a)
def one(g):
 g=g.clean()
 assert g.isValid() and len(g.Solids())==1 and g.Volume()>0
 return g.Solids()[0]
def poly(plane,pts,a,b,fillet=0):
 origin={'XY':(0,0,a),'XZ':(0,-a,0),'YZ':(a,0,0)}[plane]
 w=cq.Workplane(plane,origin=origin).polyline(pts).close().extrude(b-a)
 if fillet:w=w.edges('|'+{'XY':'Z','XZ':'Y','YZ':'X'}[plane]).fillet(fillet)
 return w.val()
def shell(r,spread=0):
 # Continuous tapered load-bearing box. The sloped nose sits on a 45 degree return.
 pts=shapeplan(r,spread)
 w=cq.Workplane('XY',origin=(0,0,-31)).polyline(pts).close().extrude(45)
 edges=[e for e in w.edges('|Z').vals() if e.Center().x<40]
 outer=w.newObject(edges).fillet(1.6).val()
 prof=poly('XZ',roof(r)+[(49,-14.65),(32.65,-31.),(-130,-31.)],-50,50)
 return one(outer.intersect(prof))
def hardware(r):
 x,y=nut(r)
 cuts=[cyl((x,y,-32),(0,0,1),5.30,49)]
 for a in range(4):
  theta=pi*a/2-(0 if r else ANG)
  dx=x+8.1315*cos(theta);dy=y+8.1315*sin(theta)
  cuts.extend([cyl((dx,dy,-32),(0,0,1),2.20,6.2),cq.Solid.makeCone(2.60,2.20,.4,(dx,dy,-31))])
 for s in [-1,1]:
  for z in [-17.,-1.]:
   pt=(-114.2+7.5*s,-20.0003) if r else tolocal(-75+7.5*s,-50.8)
   u,v=(0,-1) if r else (S,C)
   cuts.extend([cyl((pt[0]-u,pt[1]-v,z),(u,v,0),1.7,9),cyl((pt[0]+7*u,pt[1]+7*v,z),(u,v,0),3.15,63)])
 return cuts
def seat():
 # Ø12 ball rides on the two 70 mm guides. Keep both magnet ledges clear.
 z=-math.sqrt(7.5**2-6.3**2)
 top=cq.Workplane(obj=box(-20.6,38.,-9.7,9.7,-4.,18))
 top=top.edges('|Z and <X').fillet(3).val()
 cuts=[top,poly('YZ',[(-5.4,2),(5.4,2),(5.4,-4),(4,-5.35),(-4,-5.35),(-5.4,-4)],-20.6,38),
        box(-19.5,38.,-4.,4.,-6.35,-5.25),box(-35.5,50.,-5.2,5.2,-9.6,-6.25)]
 for s in [-1,1]:
  scale=7.45/7.5
  cuts.extend([ax(-23.35,39,s*6.30*scale,z*scale,1.55),ax(38.,49,s*6.3,z,1.68),ax(TIP-5.2,49,s*10.5,-8.6,2.2)])
 return cuts
def blank(r,spread=0):
 return one(shell(r,spread).cut(*hardware(r),*seat()))
def tunnel(r,w=13.0,b=-29.0,c=4.6,h=-12.8,start=None):
 x=start if start else (-67 if r else -40)
 prof=[(-w,b),(w,b),(w,h-w+c),(c,h),(-c,h),(-w,h-w+c)]
 return poly('YZ',prof,x,50,1.1)
def highcells(r,outer=13.05,inner=7.65):
 for s in [-1,1]:
  yield poly('YZ',[(s*y,z) for y,z in [(inner,-10.8),(9.3,-8.0),(outer,-6.9),(outer,-16.65)]],-34,39.3,.7)
def brace(x,th=2.2,angle=0.,size=8.5):
 b=poly('YZ',[(-14,-30.),(14,-30.),(14,-12.2),(-14,-12.2)],-th/2,th/2)
 hole=poly('YZ',[(-size,-26.8),(size,-26.8),(size,-22.8),(2.5,-16.2),(-2.5,-16.2),(-size,-22.8)],-3,3,1.25)
 return b.cut(hole).rotate((0,0,0),(0,0,1),angle).translate((x,0,0))
def slab(xy,bot,top,r=.85):
 return poly('XY',xy,bot,top,r)
def line(a,b,width,bot,top):
 x,y=a;dx,dy=b[0]-x,b[1]-y
 nx,ny=-dy/math.hypot(dx,dy),dx/math.hypot(dx,dy)
 w=width/2
 return slab([(u+nx*w*s,v+ny*w*s) for (u,v),s in [(a,1),(b,1),(b,-1),(a,-1)]],bot,top,.93*w)
def post_relief(g):
 # A 0.62 mm/mm draft above the straight guide trench clears the swept Ø10 mm posts.
 rims=[]
 for z,d in [(1.2,0.),(16.,9.25)]:
  a,b=-20.6-d,38.+d
  w=cq.Workplane('XY',origin=((a+b)/2,0,z)).rect(b-a,19.4+2*d).val()
  rims.append(w.fillet2D(3.,w.Vertices()))
 return one(g.cut(cq.Solid.makeLoft(rims,ruled=True)))
def openings(g,r):
 # Paired triangular windows split the upper bridge on the longer rear arm.
 if r:
  tools=[slab([(-63,-7.7),(-46.2,-7.7),(-54.5,7.8)],-11.,17,1.8),
         slab([(-51.0,7.8),(-42.7,-6.8),(-38.,7.8)],-11.,17,1.8)]
  g=one(g.cut(*tools))
 return one(g.cut(line((-31.15,-6.9),(-28.,7.),2.0,-4.5,16)))
def shapeplan(r,extra):
 local=plan(r,extra)
 if r:
  local[-2]=(-88.,-35.1)
  local[-1]=(-124.05,-35.1)
 else:
  local[1]=tolocal(-84.9,-34.95)
  local[2]=(-73.,11.5)
 return local
def tree(r):
 # Slots are sealed or carried into the angled upper face. The lower skins meet on both sides of each slot floor.
 x,y=nut(r)
 for j in range(4):
  a=(0 if r else -ANG)+(j+.5)*pi/2
  xy=lambda distance:(x+distance*cos(a),y+distance*sin(a))
  yield line(xy(8.60),xy(12.2),1.5,-29.2,8.6)
 if r:
  slots=[((-100.,-29.4),(-87.,-29.4)),((-96.5,-23.5),(-92.8,-11.4)),
         ((-87.5,-23.5),(-76.6,-12.)),((-93,11.45),(-81.,14.55)),
         ((-76.6,13.6),(-70.,8.4)),((-69.,-8.6),(-69.,3.1)),
         ((-88.6,-16.9),(-92.8,-12.6)),((-83.5,-23.8),(-73.,-23.1)),
         ((-95.3,-6.4),(-95.3,5.8)),((-111.4,-29.),(-111.4,-23.)),
         ((-91.5,-24.8),(-81.,-26.))]
  bottom=[((-109.,-27.),(-102.,-27.)),((-64.,-17.),(-56.,-16.8))]
 else:
  slots=[((-72.,1.25),(-65.7,10.2)),((-62.,12.4),(-51.,15.0)),
         ((-50.2,-16.9),(-43.6,-11.8)),((-42.,-7.1),(-42.,5.5)),
         ((-67.9,3.9),(-68.35,-3.5)),((-54.2,9.6),(-46.,7.4)),
         ((-75.0,.1),(-69.2,-4.0)),(tolocal(-75.2,-46.),tolocal(-75.2,-38.1))]
  bottom=[((-81.8,7.9),(-74.8,2.7)),((-63.,6.),(-55.8,7.45))]
 for a,b in slots:yield line(a,b,1.51,-29.2,8.6)
 for a,b in bottom:yield line(a,b,1.48,-29.15,-22.4)
def keel(r):
 for sign in [-1,1]:
  if r and sign<0:a,b=(-61.,-18.8),(-10.,-14.8)
  elif r:a,b=(-61.,16.6),(-10.,14.8)
  else:a,b=(-39.35,sign*16.7),(-10.,sign*14.8)
  yield line(a,b,1.50,-29.2,3.25)
def deck(r):
 g=post_relief(blank(r,1.55))
 # Reinforce the loaded end with a local pair of divergent webs under the rails.
 v=tunnel(r,w=12.05,b=-29.0,h=-12.55,c=4.05)
 for x,t,a,span in [(27.6,2.75,0.,5.1),(17.,2.3,-21.,7.3),(1.,2.2,21.,7.3),(-22.,2.1,-20.,8.5)]:
  v=v.cut(brace(x,t,a,span))
 g=one(g.cut(v,*highcells(r,12.8,8.05)))
 g=openings(g,r)
 # Position narrow pockets behind each bearing face between the bolt pairs.
 cells=[*tree(r),*keel(r)]
 if r:
  cells.extend([line((-103.2,-30.7),(-101.6,-23.1),1.35,-29.15,7.),
                line((-86.,17.),(-73.,17.),1.4,-29.15,8.45)])
 else:
  cells.append(line(tolocal(-64,-46.),tolocal(-60,-39.),1.35,-29.15,8.3))
 # Return a continuous perimetric spine on both sides below the nose.
 for s in (-1,1):
  cells.append(line((-6.8,s*14.5),(9.,s*14.1),1.28,-29.2,-17.7))
 return one(g.cut(*cells))
def crown(g,r):
 slots=[]
 for s in [-1,1]:
  for z in [-17.,-1.]:
   x,y=(-114.2+s*7.5,-20.0003) if r else tolocal(-75+s*7.5,-50.8)
   u,v=(0,-1) if r else (S,C)
   plane=cq.Plane((x+7*u,y+7*v,z),xDir=(-v,u,0),normal=(u,v,0))
   if s<0:
    # The outside screw is near the end of the pad. Rise toward the open end,
    # starting at the inboard wall. Keep the first 7 mm of the seating pad intact.
    out=-1 if r else 1
    profile=[(out*a,b) for a,b in [(-2.40,1.5),(5.,1.5),(5.,9.48),(-2.40,2.08)]]
   else:
    profile=[(-2.40,1.5),(2.40,1.5),(2.40,2.08),(.52,3.96),(-.52,3.96),(-2.40,2.08)]
   slots.append(cq.Workplane(plane).polyline(profile).close().extrude(64).val())
 return one(g.cut(*slots))
def arm(r=False):
 return crown(deck(r),r)
def cap():
    c=cq.Workplane(obj=box(TIP,TIP+3,-15,15,-15.8,-3.05)).edges('|Z').fillet(1.1).val()
    slope=cq.Workplane("XZ").polyline([(TIP+.2,-3.05),(TIP+5,-5.95),(TIP+5,1),(TIP+.2,1)]).close().extrude(18,both=True).val()
    c=c.cut(slope)
    for y in [-10.5,10.5]:c=c.cut(cq.Solid.makeCylinder(1.7,7,(TIP-2,y,-8.6),(1,0,0)))
    return one(c.fuse(box(45.15,48,-4.9,4.9,-9.4,-6.45)))
def oriented(shape):
    b=shape.BoundingBox()
    return shape.translate((-b.xmin,-b.ymin,-b.zmin))
if __name__=='__main__':
    dest=HERE/'Rebuilt'
    dest.mkdir(exist_ok=True)
    left=arm()
    parts=[('Front left arm',left),('Front right arm',one(left.mirror('XZ'))),('Rear arm',arm(True)),
           ('Short cap x3',cap().rotate((0,0,0),(0,1,0),90).rotate((0,0,0),(0,0,1),-90))]
    for name,g in parts:
        print(name,round(g.Volume(),3))
        part=oriented(g)
        cq.exporters.export(part,str(dest/(name+'.step')))
        part.exportStl(str(dest/(name+'.stl')),.012,.09,relative=False)
