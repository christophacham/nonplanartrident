"""R2 250 cellular bed lift. Run with CadQuery 2.8.
Millimeters, +X along the guide rods toward the cap. The origin is the level
ball center. Input solids preserve the original R2 mounting coordinates.
The Bambu files include local print modifiers that STEP and STL cannot carry.
"""
from math import hypot,sin,cos,pi
from pathlib import Path
import cadquery as cq
HERE=Path(__file__).resolve().parent
# Nose length is coupled to the 70 mm rods, 80 mm magnet, and 2.2 mm cap tongue.
TIP=47.35
FLOOR=-31.0
BORE=2.2
TUNNEL_HALF=11.1
TUNNEL_BOTTOM=-27.6
TUNNEL_TOP=-12.95
CROWN_HALF=3.8
ROUND=1.5
def box(x0,x1,y0,y1,z0,z1):
    return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,(x0,y0,z0))
def one(part):
    shape=part.clean()
    assert shape.isValid() and len(shape.Solids())==1
    return shape.Solids()[0]
def flare(x0,width0,x1,width1,sign):
    def profile(x,w):
        yz=[(11,FLOOR),(w,FLOOR),(w,-26.8),(w-3.5,-23.3),
            (w-3.5,-4.2),(w,-.7),(w,3.6),(11,3.6)]
        return cq.Workplane('YZ',origin=(x,0,0)).polyline([(sign*y,z) for y,z in yz]).close().val()
    return cq.Solid.makeLoft([profile(x0,width0),profile(x1,width1)],ruled=True)
def compact(rear=False):
    blank=cq.Shape.importBrep(str(HERE/('Rear R2 blank.brep' if rear else 'Front R2 blank.brep')))
    g=blank.cut(box(TIP,120,-35,35,-43,12)).fuse(box(-6,TIP,-15,15,FLOOR,-17)).clean()
    w,b,h,c=TUNNEL_HALF,TUNNEL_BOTTOM,TUNNEL_TOP,CROWN_HALF
    tunnel=[(-w,b),(w,b),(w,h-w+c),(c,h),(-c,h),(-w,h-w+c)]
    v=cq.Workplane('YZ',origin=(-65 if rear else -37.5,0,0)).polyline(tunnel).close().extrude(160).edges('|X').fillet(ROUND).val()
    holes=[cq.Solid.makeCylinder(BORE,6.2,(TIP-5.2,y,-8.6),(1,0,0)) for y in [-10.5,10.5]]
    g=one(g.cut(*holes,box(-35.5,0,-5.2,5.2,-9.6,-6.25),v))
    # Restore the closed rod bores and original end interface for the final 9.35 mm.
    nose=blank.translate((-40,0,0)).intersect(box(38,TIP+1,-16,16,-15,7))
    g=g.cut(box(38,50,-16,16,-11.8,7)).fuse(nose).clean()
    neg=flare(-79,23.7,9,14.9,-1) if rear else flare(-53.5,21.3,17,14.9,-1)
    x=-76 if rear else -59
    pos=flare(x,18.6,14,14.9,1)
    crop=cq.Workplane('XY',origin=(0,0,-40)).polyline([(x-5,10),(x-5,30),(x+19,30),(x,11)]).close().extrude(50).val()
    g=one(g.fuse(neg,pos.cut(crop)))
    nose_bevel=cq.Workplane("XZ").polyline([(39.8,-31.1),(47.45,-23.45),(53,-23.45),(53,-33),(39.8,-33)]).close().extrude(37,both=True).val()
    return one(g.cut(nose_bevel))
def cap():
    c=cq.Workplane(obj=box(TIP,TIP+3,-15,15,-15.8,-3.05)).edges('|Z').fillet(1.1).val()
    slope=cq.Workplane("XZ").polyline([(TIP+.2,-3.05),(TIP+5,-5.95),(TIP+5,1),(TIP+.2,1)]).close().extrude(18,both=True).val()
    c=c.cut(slope)
    for y in [-10.5,10.5]:c=c.cut(cq.Solid.makeCylinder(1.7,7,(TIP-2,y,-8.6),(1,0,0)))
    return one(c.fuse(box(45.15,48,-4.9,4.9,-9.4,-6.45)))
def oriented(shape):
    b=shape.BoundingBox()
    return shape.translate((-b.xmin,-b.ymin,-b.zmin))
def nut(g,r):
 x,y=(-82.2,0) if r else (-55.204056,-3.542906)
 # more polymer around the 4 bosses and barrel
 g=g.fuse(cq.Solid.makeCylinder(5.86,36,(x,y,-31)))
 cuts=[cq.Solid.makeCylinder(5.30,38,(x,y,-32))]
 for a in range(4):
  theta=pi*a/2 if r else pi*a/2-0.6162969373960713
  dx=x+8.1315*cos(theta);dy=y+8.1315*sin(theta)
  cuts.extend([cq.Solid.makeCylinder(2.2,6.2,(dx,dy,-32)),cq.Solid.makeCone(2.6,2.2,.4,(dx,dy,-31))])
 return one(g.cut(*cuts))
def vert(xy,z0,z1,r):
 w=cq.Workplane('XY',origin=(0,0,z0)).polyline(xy).close().extrude(z1-z0)
 return w.edges('|Z').fillet(r).val()
def rib(p,q,w,z0=-32,z1=6):
 x,y=p;u,v=q
 dx,dy=u-x,v-y
 nx,ny=-dy/hypot(dx,dy),dx/hypot(dx,dy)
 return vert([(x+nx*w,y+ny*w),(x-nx*w,y-ny*w),(u-nx*w,v-ny*w),(u+nx*w,v+ny*w)],z0,z1,w*.94)
def web(g,x):
 # A local diaphragm holds the two lower edges together near the inward load station.
 p=cq.Workplane('YZ',origin=(x,0,0)).rect(27.2,18.9).extrude(1.8).val().translate((0,0,-21.0))
 w=cq.Workplane('YZ',origin=(x-1,0,0)).polyline([(-9,-27.),(9,-27.),(9,-23),(2.5,-16.5),(-2.5,-16.5),(-9,-23)]).close().extrude(4).edges('|X').fillet(1.8).val()
 return one(g.fuse(p.cut(w)))
def gusset(g,r,h):
 # bridge the return at the rail with an angled gusset; preserve access to the screw heads
 if r:
  aug=vert([(-117.,-28.6),(-116.,-30.-h),(-89.,-30.-h),(-77.,-27.9),(-94.,-28.6)],-31,5,1.6)
  cut=[cq.Solid.makeCylinder(3.28,26,(x,-27.0003,z),(0,-1,0)) for x in [-121.7,-106.7] for z in [-1.,-17.]]
 else:
  sn,cs=sin(.6162969373960713),cos(.6162969373960713)
  def coord(x,y):return (x*cs+y*sn,-x*sn+y*cs)
  aug=vert([coord(-84,-42.1),coord(-84,-40.8+h),coord(-63,-40.8+h),(-64,13.5),(-59,14),(-62.,7.7),(-72.,.2)],-31,5,1.25)
  cut=[cq.Solid.makeCylinder(3.28,33,(*coord(x,-43.8),z),(sn,cs,0)) for x in [-82.5,-67.5] for z in [-1.,-17.]]
 return one(g.fuse(aug.cut(*cut)))
def pocket(g,r):
 # Split the large roof above the long rear tunnel with an elongated hexagonal cell
 if r:
  g=g.cut(vert([(-60,0),(-54.8,-5.2),(-42.8,-5.2),(-37.6,0),(-42.8,5.2),(-54.8,5.2)],-10.65,6,1.8))
  g=g.cut(rib((-95,-15),(-85,-21),.9))
 return one(g)
def tunnel(g,r):
 # Lower hexagon plus two closed cells just beneath the guide seats.
 w,b,c,h=13.3,-29.3,4.5,-12.4
 outline=[(-w,b),(w,b),(w,h-w+c),(c,h),(-c,h),(-w,h-w+c)]
 v=cq.Workplane('YZ',origin=(-64 if r else -37.6,0,0)).polyline(outline).close().extrude(130).edges('|X').fillet(1.15).val()
 g=one(g.cut(v))
 for s in [-1,1]:
  pts=[(y*s,z) for y,z in [(7.48,-10.8),(9.26,-8.0),(13.1,-6.9),(13.1,-16.45)]]
  cavity=cq.Workplane('YZ',origin=(-33.,0,0)).polyline(pts).close().extrude(72.2).edges('|X').fillet(.64).val()
  g=one(g.cut(cavity))
 return g
def ramp(g,r):
 # Vertical ribs taper toward the center of the bed.
 forms=[]
 for s in [-1,1]:
  a,b,h=(-96,-63,13.0) if r else (-64 if s>0 else -58,-40,11.6)
  pts=[(a,4.2),(a,6.6),(a+h-6.6,h),(b,h),(-6.5,5.),(-6.5,4.2)]
  forms.append(cq.Workplane('XZ',origin=(0,s*10.2,0)).polyline(pts).close().extrude(-s*(3.35 if r else 3.10)).val())
 return one(g.fuse(*forms))
def arm(r=False):
 g=nut(compact(r),r)
 g=tunnel(g,r)
 g=ramp(g,r)
 g=pocket(g,r)
 g=web(g,26.8)
 g=gusset(g,r,2.4)
 top=cq.Workplane('XZ').polyline([(1.,5.0),(38,-1.65),(38,8),(1,8)]).close().extrude(24,both=True).val()
 bottom=cq.Workplane('XZ').polyline([(32,-32),(49,-15),(50,-15),(50,-36),(32,-36)]).close().extrude(25,both=True).val()
 return one(g.cut(top,bottom))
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
