"""Second radial carrier study. Units mm. Local X toward bed center, Z up.
Stock manufacturer's guide solids are downloaded separately (see Buy and build).
Fastener threads are represented by cylinders, not threaded interfaces.
"""
from v1 import tr, src, dest, root, module, Z, zero, labels, angles, box, one, ax, post, sphere, bounds, overlap, radial, points, dirs, Rotation, stock_arm
import numpy as np, math, cadquery as cq, sys, os
from pathlib import Path
from functools import lru_cache
dark='364554';metal='a7b5bf';teal='009391';copper='c99143';red='cb4634'
rail_floor=-25.
screwxs=[-29.,-4.,21.,46.]
corners=[(x,y)for x in (-7.5,7.5)for y in (-10.,10.)]
def stadium(x0,x1,y0,y1,z0,z1,r):
    return cq.Workplane(obj=box(x0,x1,y0,y1,z0,z1)).edges('|Z').fillet(r).val()
def updated(source):
    # Keep the mounting end intact. A full-width root closes the former truss cavities.
    old=source.intersect(box(-135,-43.5,-60,60,-33,19))
    base=stadium(-44.4,61.,-17.5,17.5,-31.,rail_floor,3.0)
    rootwall=box(-43.5,-42.3,-16,16,-31.,1.5)
    webs=[]
    for sign in [-1,1]:
        a,b=sorted([sign*14.35,sign*17.5])
        # Stop faces land on the shoe, clear of carriage wipers.
        for shape in [[(-43.5,-29.),(-43.5,3.5),(-34.5,-5.5),(-28.5,-5.5),(-28.5,-29.)],
                      [(45.5,-29.),(45.5,-5.5),(51.,-5.5),(58.,-15.),(58.,-29.)]]:
            webs.append(tr.poly('XZ',shape,-b,-a))
        a,b=sorted([sign*14.35,sign*17.5])
        webs.append(box(-30.,47.,a,b,-28.,-20.5))
        inner,outer=sorted([sign*6.6,sign*15.0])
        webs.append(tr.poly('XZ',[(-43.5,-29),(-43.5,3.5),(-39.,-1.),(-39.,-29.)],-outer,-inner))
        webs.append(tr.poly('XZ',[(54.,-29),(54.,-10.),(58.,-15.),(58.,-29.)],-outer,-inner))
    g=one(old.fuse(base,rootwall,*webs))
    cuts=[]
    for x in screwxs:
        cuts.extend([post(x,0,-29.5,-24.5,2.2),post(x,0,-32,-29.,1.7),cq.Solid.makeCone(2.2,2.60,.4,(x,0,-25.4))])
    for s in [-1,1]:
        for x in (-21.0,-2.0,17.0,36.0):
            cuts.append(stadium(x-6.8,x+6.8,s*10-2.5,s*10+2.5,-36,-24.,2.45))
    return one(g.cut(*cuts))
def swap(g,axis,ang,shift):
    return g.rotate(zero,axis,ang).translate(tuple(shift))
@lru_cache(None)
def vendor():
    base=Path(os.environ.get('WORK',src/'cache'))
    rail,block=[cq.importers.importStep(str(base/(nm+'.stp'))).val().Solids()[0]for nm in ['rail','block']]
    # Rail native length along +Z and carriage native length along +Y.
    rail=swap(rail,(1,1,1),120,(-41.5,0,rail_floor))
    # With the vendor axes, rotate 120 about (1,1,1) -> X->Y,Y->Z,Z->X.
    block=swap(block,Z,-90,(-16.8506,0,rail_floor))
    assert np.allclose(bounds(rail).ravel(),[-41.5,-6,-25.,58.5,6,-17],atol=.005)
    # Replicate tapped thread major diameters only in the assembly proxy.
    holes=[post(x,y,-15.5,-11.99,1.51)for x,y in corners]
    block=one(block.cut(*holes))
    return rail,block
def screw(x,y,seat,length):
    shaft=post(x,y,seat-length,seat,1.475)
    head=cq.Workplane(obj=post(x,y,seat,seat+3,2.75)).edges('>Z').fillet(.20).val()
    tool=cq.Workplane('XY',origin=(x,y,seat+1.55)).polygon(6,2.89).extrude(2).val()
    return one(shaft.fuse(head).cut(tool))
def lid():
    g=stadium(-12.4,12.4,-14.,14.,0.,6.6,3.55)
    g=cq.Workplane(obj=g).edges('>Z').chamfer(.55).val()
    # Open from the split face. The throat is just under 14 mm.
    cuts=[sphere(8.075),cq.Solid.makeCone(6.94,9.39,3.35,(0,0,4.10))]
    for x,y in corners:cuts.extend([post(x,y,-.5,7,1.7),post(x,y,5.,7,3.0)])
    return one(g.cut(*cuts))
def lower():
    # The square corners carry overtravel loads on the four raised side stops.
    g=cq.Workplane(obj=stadium(-14.,14.,-17.3,17.3,-12.,0.,.85)).edges('>Z').chamfer(.6).val()
    return one(g.cut(sphere(8.075),*[post(x,y,-13.,.2,1.7) for x,y in corners]))
def top():
    # RS PRO 144-3623. Ø16, 15 tall, 7 deep M5 at +7. Small flat modeled by clipping the sphere.
    yield 'RS 144-3623 ball',one(sphere(8).cut(box(-10,10,-10,10,7.,10.),post(0,0,0,10,2.51))),copper
    g=post(0,0,.5,30.5,2.47).cut(cq.Workplane('XY',origin=(0,0,27.8)).polygon(6,2.89).extrude(3).val())
    yield 'M5 x 30 flat point',one(g),metal
    yield 'Spacer 7 x 5.4 x 8',one(post(0,0,7.,15.,3.5).cut(post(0,0,6.,16.,2.7))),metal
    g=cq.Workplane('XY',origin=(0,0,15.)).polygon(6,16/math.sqrt(3)).extrude(10).edges('>Z or <Z').chamfer(.32).val()
    yield 'Wurth 970100581',one(g.cut(post(0,0,14.,26.,2.51))),'98a5ad'
def stud():return cq.Compound.makeCompound([g for n,g,c in top()])
def cartridge():
    rail,block=vendor()
    yield 'HIWIN MGNR12R100HM',rail,'8c9daa','guide'
    for x in screwxs:
        yield 'Rail M3 x 8',screw(x,0,-21.5,8),'536373','guide'
        yield 'M3 heat insert envelope',one(post(x,0,-29,-25,2.19).cut(post(x,0,-30,-24,1.51))),copper,'guide'
    yield 'HIWIN MGN12C short',block,'607680','slide'
    yield 'Shoe with lower seat',lower(),teal,'slide'
    yield 'Top clamp',lid(),'39bdb2','slide'
    for x,y in corners:yield 'Clamp M3 x 20',screw(x,y,5.,20),metal,'slide'
    for n,g,c in top():yield n,g,c,'stud'
if __name__=='__main__':
    from v1 import localCheck
    rails=vendor()
    print('Rail and block',*[bounds(g) for g in rails],overlap(*rails))
    items=list(cartridge())
    for i in [0,2]:
        g=updated(stock_arm(i))
        print('Base',i,bounds(g),g.Volume(),g.isValid())
        localCheck([('Arm',g,dark,'guide')]+items)
