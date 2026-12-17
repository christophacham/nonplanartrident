"""R2 Y-frame. One bolt per end in the bottom slot. Inward local X. mm."""
from yframe import *
import yframe as y
here=Path(__file__).resolve().parent.parent
out=here/'CAD'
offsets=(4.,4.,-6.5)
PAD=16.85
END=0.15
DEPTH=8.5
seat=23.8
LIP=1.8
def tips(k):
    return (-17.5+offsets[k],82.5+offsets[k])
def travel(k):
    a,b=tips(k)
    return a-END+LIP+PAD-CART,b+END-LIP-PAD-CART
@lru_cache(None)
def cap():
    # z 27 is the T slot face. Recess goes on the exposed underside.
    # Straight end cap, open towards +X. A recessed button fixes it to the extrusion.
    g=stadium(-4.25,4.25+LIP,-9,9,21.75,27,1.)
    g=cq.Workplane(obj=g).edges('<Z').chamfer(.7).val()
    g=g.cut(box(4.25,9,-6.25,6.25,19,28))
    return one(g.cut(post(0,0,20,28,1.7),post(0,0,20,seat,3.05)))
@lru_cache(None)
def bits():
    bolt=flip(topScrew(0,0,-seat,8.,r=1.48,cap=2.85,ht=1.65,key=2.))
    return [('Rail stop',cap(),'e87732'),('Cap M3x8 button',bolt,steel),('Cap M3 T nut',slot(3,False).translate((0,0,27)),chrom)]
def ends(k):
    for i,x in enumerate(tips(k)):
        for n,g,c in bits():
            if i:g=turn(g,180)
            yield ('Outer ' if not i else 'Inner ')+n,g.translate((x+(1 if i else -1)*(END+DEPTH/2),0,0)),c,'bed'
def holder(k):
    if k!=2:return
    for x in sideholes:
        def side(g):return g.rotate(zero,X,90)
        yield 'Stay T nut M5',side(slot(5,True)).translate((x,-10,37)),alu,'bed'
        yield 'Stay spacer 9mm',side(tubeZ(x,0,10,19,2.65,5)).translate((0,0,37)),chrom,'bed'
        yield 'Stay button M5x20',side(topScrew(x,0,25,20)).translate((0,0,37)),iron,'bed'
def shifted(item,k):
    n,g,c,m=item
    if n=="Rail slot nut M3" and bounds(g)[0,0]>60:g=turn(g.translate((-70,0,0)),180).translate((70,0,0))
    if n.startswith(('Rail slot nut','MGN12 rail','Rail M3x8')):g=g.translate((offsets[k],0,0))
    return n,g,c,m
def mount_new(k):
    for row in mountset(k):
        if row[0].startswith('Limit strip'):break
        yield shifted(row,k)
    yield from ends(k)
def mech(k):
    for row in y.mech(k):yield shifted(row,k)
@lru_cache(None)
def revised():
    group=[*hubset(),*extras()]
    for k in range(3):
        for n,g,c,m in [*mount_new(k),*holder(k),*mech(k)]:group.append((labels[k]+' '+n,put(g,k),c,m,k))
    return group+list(common())
def stage_new():
    parts=[*hubset()]
    for k in range(3):
        for n,g,c,m in [*mount_new(k),*(shifted(r,k)for r in track())]:
            if n.startswith(('Travel bumper','Stop M3')):continue
            parts.append((labels[k]+' '+n,put(g,k),c,m,k))
    return [(n,g.translate(tuple(-cen-[0,0,27])),c,m,k)for n,g,c,m,k in parts]
def contact():
    block=list(track())[1][1]
    with (out/'Stop contact.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['Station','End','Travel from level','Carrier gap','Block to cap','Rail past block'])
        for k in [0,1,2]:
            for i,s in enumerate(travel(k)):
                h=list(ends(k))[i*3][1]
                a=shoe().translate((s,0,0))
                b=block.translate((s,0,0))
                tail=(1 if not i else -1)*(bounds(b)[i][0]-tips(k)[i])
                row=[labels[k],['outer','inner'][i],*[round(x,5) for x in (s,a.distance(h),b.distance(h),tail)]]
                print(row,flush=True);w.writerow(row)
if __name__=='__main__':
    contact()
    for k in (0,2):
        a=[*mount_new(k),*holder(k),*mech(k)]
        print('local',k,list(hits(a)),flush=True)
    print(len(revised()),flush=True);checks(revised());print('done')
