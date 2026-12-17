"""Compact R2 arms. Run with CadQuery 2.8. Lengths are in mm.
The origin is the level ball center. +X points inward along the rods.
Front and rear inputs contain the original R2 drive and rail interfaces.
"""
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
def arm(rear=False):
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
