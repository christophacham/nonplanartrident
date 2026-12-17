"""Stock 20-series angle + M5 coupling nut stops for the underside of the Y frame.
The stop positions are relative to the level fork pin (+X inwards). Dimensions in mm.
Catalog envelopes for fit review, not parts to manufacture.
"""
from yframe import *
import yframe as previous
here=Path(__file__).resolve().parent.parent
out=here/'CAD'
positions=(-16.,81.5)
signs=(1,-1,1)
def bracket():
    # Plain 20x20x18, 3 mm thick, lateral 5.5 bore and 5.5 x 12 slot in foot.
    plate=tr.poly('YZ',[(10,27),(30,27),(30,30),(13,30),(13,47),(10,47)],-9,9)
    w=cq.Workplane(obj=plate)
    e=[e for e in w.edges('|X').vals() if e.Center().y<10.1 and e.Center().z<27.1]
    g=w.newObject(e).fillet(2.5).val()
    bore=turn(ax(8,15,0,37,2.75))
    hole=cq.Workplane('XY',origin=(0,21.5,25.)).slot2D(12.,5.5,90).extrude(8).val()
    return one(g.cut(bore,hole))
def hammer():
    # Standard short M5 hammer nut in 6 mm slot. 5.8 nominal installed width along slot.
    g=tr.poly('YZ',[(-4.95,2.),(4.95,2.),(4.95,2.78),(2.42,5.31),(-2.42,5.31),(-4.95,2.78)],-2.9,2.9,.11)
    return one(g.fuse(stadium(-2.9,2.9,-2.86,2.86,1.15,2.7,.5)).cut(post(0,0,0,7,2.52)))
@lru_cache(None)
def unitparts():
    # local bracket on the +Y side. Flat leading faces perpendicular to rail travel.
    # The side screw passes through the 3mm flange. Low button heads clear one another.
    h=turn(nut(12.,27.,8.,2.52),30)
    return [('Angle 20x20x18',bracket(),'536c7c'),
     ('Slot 6 hammer M5',hammer().rotate(zero,X,90).translate((0,10.,37.)),alu),
     ('M5x8 low button',topScrew(0,0,13.,8.,cap=4.6,ht=2.5).rotate(zero,X,-90).translate((0,0,37.)),steel),
     ('Stop post M5 L15',h.translate((0,20.,0)),'e28b30'),
     ('M5x12 low button',topScrew(0,20.,30.,12.,cap=4.6,ht=2.5),steel)]
def ends(k):
    for j,x in enumerate(positions):
        for n,g,c in unitparts():
            if signs[k]<0 or (k==2 and j==0):g=one(g.mirror('XZ'))
            yield ('Outer ' if j==0 else 'Inner ')+n,g.translate((x,0,0)),c,'bed'
def holder(k):
    if k!=2:return
    for x in sideholes:
        def side(g):return g.rotate(zero,X,90)
        yield 'Stay T nut M5',side(slot(5,True)).translate((x,-10,37)),alu,'bed'
        yield 'Stay spacer 9mm',side(tubeZ(x,0,10,19,2.65,5)).translate((0,0,37)),chrom,'bed'
        yield 'Stay button M5x20',side(topScrew(x,0,25,20)).translate((0,0,37)),iron,'bed'
def mount_new(k):
    for n,g,c,m in mountset(k):
        if n.startswith('Limit strip'): break
        yield n,g,c,m
    yield from ends(k)
@lru_cache(None)
def revised():
    group=[*hubset(),*extras()]
    for k in range(3):
        for n,g,c,m in [*mount_new(k),*holder(k),*mech(k)]:group.append((labels[k]+' '+n,put(g,k),c,m,k))
    return group+list(common())
def stage_new():
    parts=[*hubset()]
    for k in range(3):
        for n,g,c,m in [*mount_new(k),*track()]:
            if n.startswith(('Travel bumper','Stop M3')):continue
            parts.append((labels[k]+' '+n,put(g,k),c,m,k))
    return [(n,g.translate(tuple(-cen-[0,0,27])),c,m,k)for n,g,c,m,k in parts]
def contact():
    g=shoe()
    for k in [0,1,2]:
        for i,s in enumerate([-35.7,16.2]):
            h=list(ends(k))[3+5*i][1]
            edge=g.translate((s,0,0))
            print('k,slide, shoe-to-stop distance, remaining MGN rail beyond block',k,s,edge.distance(h),min(CART+s-17.844+17.5,82.5-CART-s-17.845),flush=True)
def inspect():
    contact()
    for k in [0,1,2]:
        a=[*mount_new(k),*holder(k),*mech(k)]
        print('local',k,[(n1,n2,v) for n1,n2,v in hits(a)],flush=True)
    print('all',len(revised()),len(stage_new()),flush=True)
    checks(revised())
    print('done')
if __name__=='__main__':inspect()
