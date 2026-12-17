"""R2 250. Radial motion with a captive slider and two-piece spherical seat.
Arm coordinates are relative to the ball at level. +X points in, +Z points up.
All dimensions are millimeters. Threads and running fits are illustrative.
"""
import cadquery as cq
import sys, numpy as np, math, importlib.util
from pathlib import Path
from functools import lru_cache
src=Path(__file__).resolve().parent
dest=src.parent
root=dest.parent
sys.path.insert(0,str(root/'MK1 comparison'))
from compare import radial,points,dirs
from scipy.spatial.transform import Rotation
def module(path, name):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
tr=module(root/'Four-wall truss arms/Source/build.py','truss')
box,one,ax=tr.box,tr.one,tr.ax
Z=(0,0,1)
zero=(0,0,0)
shaftZ=-12.1
shafts=(-8.6,8.6)
bolts=[(x,y) for x in [-8.7,8.7] for y in [-10.25,10.25]]
rearwall,frontwall=-26.5,43.5
labels=['FL','FR','Rear']
angles=np.degrees(np.arctan2(dirs[:,1],dirs[:,0]))
metal='becbd4'
dark='343f4b'
teal='008e92'
copper='d9a454'
red='d64835'
def post(x,y,a,b,r):
    return cq.Solid.makeCylinder(r,b-a,(x,y,a),Z)
def stock_arm(i):
    return tr.arm(i==2) if i!=1 else one(tr.arm().mirror('XZ'))
def updated(source):
    # Preserve the full rail/T8 mounting end of the original arm. The split
    # plane falls outside the old magnet pocket and the T8 flange pattern.
    left=source.intersect(box(-135,-36.5,-60,60,-33,19))
    deck=tr.poly('XZ',[(-36.5,-31),(43.5,-31),(43.5,-19.5),(-26.5,-19.5),
                       (-26.5,-3.5),(-29.,-3.5),(-36.5,7.5)],-15,15)
    g=left.fuse(deck)
    cuts=[]
    for y in shafts:
        cuts += [ax(-32.3,-26,y,shaftZ,3.08),ax(37.8,44,y,-25,2.20),ax(33.9,38.1,y,-25,1.58)]
    for j in range(4):
        x=-23.2+j*14
        p=[(x,-10),(x+10.,-10),(x+5.,10)]
        if j%2:p=[(a,-b) for a,b in p]
        cuts.append(tr.poly('XY',p,-32,-18,1.45))
    return one(g.cut(*cuts))
def stop():
    g=cq.Workplane(obj=box(43.5,50.5,-15,15,-31,-3.5)).edges('|X').fillet(2.3).val()
    cuts=[]
    for y in shafts:
        cuts.extend([ax(43.,48.25,y,shaftZ,3.08),ax(43.,51.,y,-25,1.7)])
    cuts.append(tr.poly('YZ',[(-4,-2),(4,-2),(2.5,-17),(-2.5,-17)],43.,51.,1.3))
    return one(g.cut(*cuts))
def sphere(radius):
    return cq.Solid.makeSphere(radius,angleDegrees1=-90)
def stud():
    # One-piece spherical stud. Rotate freely under the converging lip.
    body=sphere(8).fuse(post(0,0,6.8,13,2.8),cq.Solid.makeCone(2.8,5.,2.,(0,0,13)),
                          post(0,0,15,25,5),post(0,0,25,30.5,2.47))
    return one(body.cut(box(-7,-4,-7,7,16,24),box(4,7,-7,7,16,24)))
def lower():
    body=cq.Workplane(obj=box(-12,12,-14.1,14.1,-17.7,0)).edges('|Z').fillet(2.4).val()
    cuts=[sphere(8.06)]
    for y in shafts: cuts.append(ax(-13,13,y,shaftZ,4.03))
    for x,y in bolts: cuts.append(post(x,y,-6.7,1,1.26))
    return one(body.cut(*cuts))
def lid():
    body=cq.Workplane(obj=box(-12,12,-14.1,14.1,0,7.5)).edges('|Z').fillet(2.4).edges('>Z').chamfer(.45).val()
    cuts=[sphere(8.06),cq.Solid.makeCone(6.7,9.5,3.9,(0,0,4.4))]
    for x,y in bolts:cuts.extend([post(x,y,-1,8,1.37),post(x,y,4.65,9,2.46)])
    return one(body.cut(*cuts))
def screw(x,y):
    g=post(x,y,-5.35,4.65,1.215).fuse(post(x,y,4.65,7.15,2.24))
    key=cq.Workplane('XY',origin=(x,y,5.8)).polygon(6,2.31).extrude(2).val()
    return one(g.cut(key))
def end_screw(y):
    head=ax(50.5,52.15,y,-25,2.8)
    hole=cq.Workplane('YZ',origin=(51.05,y,-25)).polygon(6,2.31).extrude(1.8).val()
    return one(head.fuse(ax(34.5,50.5,y,-25,1.47)).cut(hole))
def cartridge():
    yield 'Stop bridge',stop(),red,'guide'
    for y in shafts:
        yield 'Shaft 6 x 80',ax(-32,48,y,shaftZ,3),metal,'guide'
        yield 'Stop M3 x 16',end_screw(y),metal,'guide'
        yield 'M3 insert',one(ax(38.5,43.5,y,-25,2.18).cut(ax(38,44,y,-25,1.5))),copper,'guide'
        yield 'Plain bush',one(ax(-11.85,11.85,y,shaftZ,4).cut(ax(-13,13,y,shaftZ,3.06))),copper,'slide'
    yield 'Socket lower',lower(),teal,'slide'
    yield 'Captive lip',lid(),'20b8b0','slide'
    for x,y in bolts:yield 'Socket M2.5 x 10',screw(x,y),metal,'slide'
    yield '16 mm spherical stud',stud(),copper,'stud'
def bounds(g):
    b=g.BoundingBox()
    return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
def overlap(g,h):
    b,c=bounds(g),bounds(h)
    if np.any((b[1]-c[0]<1e-5)|(c[1]-b[0]<1e-5)):return 0
    return sum(t.Volume() for t in g.intersect(h).Solids())
def localCheck(parts):
    for shift in (-14.5,0.,31.5):
        group=[]
        for n,g,c,m in parts:
            a=g if m=='guide' else g.translate((shift,0,0))
            for name,b,k in group:
                if shift and (k=='guide')==(m=='guide'):continue
                v=overlap(a,b)
                if v>.0001:print('Clash',n,name,shift,v,flush=True)
            group.append((n,a,m))
def test():
    items=list(cartridge())
    for n,g,c,b in items:print(n,round(g.Volume(),1),g.isValid(),flush=True)
    for i in (0,2):
        orig=stock_arm(i)
        g=updated(orig)
        print(i,bounds(g),g.Volume(),flush=True)
        localCheck([('Root',g,dark,'guide')]+items)
if __name__=='__main__':test()
