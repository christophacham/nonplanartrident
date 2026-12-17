"""Fixed loom keeper for the four-wall lift. Run with CadQuery 2.8.
Millimeters in Trident R2 Main coordinates. The installed CPAP cable center is X -165.5 at the clip.
The 42 STEP supplied with this set includes the matching cable, clip and original mounting pad.
"""
from pathlib import Path
import cadquery as cq
Z=(0,0,1)
def box(a,b,rd=0,ax='|Z'):
    x,y,z=[v-u for u,v in zip(a,b)]
    w=cq.Workplane().box(x,y,z,centered=False)
    if rd:w=w.edges(ax).fillet(rd)
    return w.val().translate(a)
def cyl(p,d,r,h):return cq.Solid.makeCylinder(r,h,p,d)
def mount(x=-165.5,sx=-174.,z=-427):
 seat=box((sx-6,376.6,z-6),(sx+6,379.6,z+6),1.9,'|Y')
 pts=[(x-4.9,364),(x+4.9,364),(x+4.9,369),(sx+4.9,378.1),(sx-4.9,378.1),(x-4.9,370)]
 stem=cq.Workplane('XY',origin=(0,0,z-6)).polyline(pts).close().extrude(11).edges('|Z').fillet(.82)
 hook=cyl((x,364,z-6),Z,5.3,11)
 hold=seat.fuse(stem.val()).fuse(hook).cut(cyl((x,364,z-7),Z,3.18,14)).cut(box((x-2.27,355,z-7),(x+2.27,364,z+6))).clean()
 assert hold.isValid() and len(hold.Solids())==1
 return hold.Solids()[0]

if __name__=='__main__':
    d=Path(__file__).resolve().parent/'Rebuilt'
    d.mkdir(exist_ok=True)
    g=mount()
    b=g.BoundingBox()
    g=g.translate((-b.xmin,-b.ymin,-b.zmin))
    g.exportStl(str(d/'Rear cable clip.stl'),.008,.06,relative=False)
    cq.exporters.export(g,str(d/'Rear cable clip.step'))
