"""R2 rail cap revision. Dimensions in mm and coordinates relative to the level fork pin."""
from cap import *
import cap as prior
import v4
from export4 import sg
here=Path(__file__).resolve().parent.parent
out=here/'CAD'
results=here/'Analysis'
oldshoe=v4.shoe
oldfork=v4.root4
def carrier(style='new'):
    if style=='old':return oldshoe().clean()
    base=bevel(stadium(27.5,57.5,-14,14,9,14,3.),.25)
    b=ax(30.55,54.45,0,0,8.)
    web=box(30.55,54.45,-8,8,0,10)
    g=base.fuse(b,web).clean()
    if style=='new':
        w=cq.Workplane(obj=g)
        edges=[e for e in w.edges('|X').vals() if abs(e.Center().z-9)<1.e-5 and abs(abs(e.Center().y)-8)<.001]
        g=w.newObject(edges).fillet(1.25).val()
    holes=[ax(25,60,0,0,5.)]
    for x,y in corners:holes.extend([post(CART+x,y,8.7,15,1.7),post(CART+x,y,-11,9,3.15)])
    return one(g.cut(*holes).clean())
def solidneck():
    g=oldfork(2)
    s=tr.poly('XZ',[(-59.,-13),(-20,-13),(-11,-8),(-11,4),(-34,7),(-59.,8)],-14,14)
    return one(g.fuse(s).clean())
def wide(k):
    # Deepen the high-moment side of the neck with a pair of tapered haunches
    if k==1:return one(wide(0).mirror('XZ'))
    g=solidneck() if k==2 else oldfork(0)
    back=-59. if k==2 else -39.
    # Hold the underside flat. Taper added width before the fork ears.
    pts=[(back,-17.),(back+4,-17.),(-16.,-14),(-16.,14),(back+4,17.),(back,17.)]
    add=tr.poly('XY',pts,-13,9)
    clip=tr.poly('XZ',[(back,-13),(-20,-13),(-11,-8),(-11,4),(-34,7),(back,8)],-18,18)
    return one(g.fuse(add.intersect(clip)).clean())
@lru_cache(None)
def formed(k):
    if k!=2:return wide(k)
    # Taper toward the eye. Lower the top by the outer cap sweep.
    a=tr.poly('XY',[(-59,-19),(-48,-19),(-16,-14),(-16,14),(-48,19),(-59,19)],-13,9)
    b=tr.poly('XZ',[(-59,-13),(-20,-13),(-11,-8),(-11,4),(-34,7),(-59,8)],-20,20)
    cut=tr.poly('XZ',[(-59,8),(-46,4.35),(-24,4.35),(-16,6),(-16,14),(-59,14)],-23,23)
    return one(oldfork(k).fuse(a.intersect(b)).clean().cut(cut).clean())
def fixture():
    g=carrier()
    mount=box(29.5,55.5,-13.5,13.5,14,20)
    # The loading mandrel touches only the two 10 mm bearing lands.
    bar=box(-5,5,-5,5,-7,7).fuse(ax(3,54.45,0,0,4),ax(30.55,40.55,0,0,5),ax(44.45,54.45,0,0,5)).clean()
    sg('5F Carrier bench',[(n,x,c,'test',0)for n,x,c in [('Support',mount,'495975'),('Carrier',g,blue),('Load pad',bar,'E5A54E')]],out)
def bodyfiles():
    for name,g in [('old',carrier('old')),('new',carrier()),('front',oldfork(0)),('back',oldfork(2)),('solid',solidneck()),('hub',hub()),('cap',cap()),('frontW',formed(0)),('backW',wide(2)),('rearFinal',formed(2))]:
        print(name,g.isValid(),len(g.Solids()),round(g.Volume(),3),flush=True)
        cq.exporters.export(g,str(results/(name+'.step')))
if __name__=='__main__':
    fixture();bodyfiles()

def replace_station(row,k):
    n,g,c,m=row
    if n=='Roll carrier':g=carrier()
    if n=='Z fork':g=formed(k)
    return n,g,c,m
@lru_cache(None)
def revised():
    group=[*hubset(),*extras()]
    for k in range(3):
        for row in [*mount_new(k),*holder(k),*mech(k)]:
            n,g,c,m=replace_station(row,k)
            group.append((labels[k]+' '+n,put(g,k),c,m,k))
    return group+list(common())
def stage_new():
    parts=[*hubset()]
    for k in range(3):
        for row in [*mount_new(k),*(shifted(r,k) for r in track())]:
            n,g,c,m=replace_station(row,k)
            if n.startswith(('Travel bumper','Stop M3')):continue
            parts.append((labels[k]+' '+n,put(g,k),c,m,k))
    return [(n,g.translate(tuple(-cen-[0,0,27])),c,m,k)for n,g,c,m,k in parts]
