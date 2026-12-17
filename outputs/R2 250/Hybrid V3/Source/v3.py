"""Trident R2, bought SA4T/K + two 694ZZs. Local origin at eye centre,
X along slide inwards, Y across guide. Units mm. Nominal bearing envelopes,
unthreaded major-diameter tap proxies. Geometry for procurement and cold trials.
"""
from library import *
import csv,json
here=Path(__file__).resolve().parent.parent
out=here/'CAD'
X=(1,0,0);Y=(0,1,0)
steel='a4b2c1';alu='495e71';ocean='127990';warm='dc8332';gun='354457';nickel='c7cfd6'
def turned(g,v=1):return g.rotate(zero,Z,90*v)
def bezel(g,amt=.25):
    return one(cq.Workplane(obj=g).edges('>Z or <Z').chamfer(amt).val())
def tube(a,b,ro,ri):return one(ax(a,b,0,0,ro).cut(ax(a-1,b+1,0,0,ri)))
def hexbar(z,h,af):return cq.Workplane('XY',origin=(0,0,z)).polygon(6,2*af/math.sqrt(3)).extrude(h).val()
def jam():
    a=hexbar(21.,3.1,7.).fuse(cq.Solid.makeCone(4.02,5.,.75,(0,0,23.85)),post(0,0,24.60,25.,5.))
    return one(a.cut(post(0,0,20.5,26.,2.015)))
def eye():
    # Chart 14 OD, B7, C1 5.3, centre to tip 30, threaded last 17.
    # Check inner geometry/neck against sample, no internal race construction implied.
    h=cq.Workplane(obj=ax(-2.65,2.65,0,0,7)).edges('%Circle').fillet(.5).val()
    n=tr.poly('YZ',[(-4.6,4.3),(-2.65,9),( -2.65,11),(2.65,11),(2.65,9),(4.6,4.3)],-2.65,2.65,.42)
    g=one(h.fuse(n,post(0,0,9.5,12.35,2.65),cq.Solid.makeCone(2.65,2,.65,(0,0,12.35)),post(0,0,12.95,30.,1.98)))
    return one(g.cut(sphere(4.78).rotate(zero,Y,90),ax(-8,8,0,0,4.45)))
def ball():
    return one(sphere(4.76).rotate(zero,Y,90).intersect(box(-3.5,3.5,-6,6,-6,6)).cut(ax(-6,6,0,0,2.005)))
def bearing():
    a=cq.Workplane(obj=tube(14,18,5.50,2.)).edges('%Circle').fillet(.12).val()
    # shallow face recesses isolate the contact lands
    return one(a.cut(tube(13.8,14.18,4.65,3.06),tube(17.82,18.2,4.65,3.06)))
def shoulder(L,at):
    g=cq.Workplane(obj=ax(-3.5,0,0,0,3.50)).edges('<X').chamfer(.23).val()
    sh=g.fuse(ax(0,L,0,0,1.99),ax(L,L+5.75,0,0,1.475),cq.Solid.makeCone(1.475,1.225,.25,(L+5.75,0,0),X))
    return one(sh.cut(cq.Workplane('YZ',origin=(-3.6,0,0)).polygon(6,3.4641).extrude(2.5).val())).translate((at,0,0))
def rocker():
    g=bezel(stadium(-8.75,8.75,-13.3,13.3,-3.9,3.9,2.75),.45)
    # Each shoulder clamps the inner race at its flat, outside of the shield.
    window=stadium(-3.51,3.51,-7.70,7.70,-5.,5.,1.4)
    g=one(g.cut(window,ax(-10,-3.3,0,0,2.025),ax(3.3,10.,0,0,1.505),
                turned(ax(-17,17,0,0,1.505))))
    return g
def shoe():
    # Flat base with a pair of line-bored bearing towers and large stop pads.
    g=bezel(stadium(-14,14,-18.2,18.2,-15,-11.8,1.2),.24)
    for s in [-1,1]:
        lo,hi=sorted((s*13.6,s*18.2))
        foot=tr.poly('XZ',[(-8.8,-12.4),(-8.8,-10.6),(-7.4,-6),(-7.4,0),(7.4,0),(7.4,-6),(8.8,-10.6),(8.8,-12.4)],-hi,-lo)
        cap=turned(ax(lo,hi,0,0,7.4))
        g=one(g.fuse(foot,cap))
    cuts=[turned(ax(-20,20,0,0,4.7)),turned(ax(14,19,0,0,5.5)),turned(ax(-19,-14,0,0,5.5))]
    for x,y in corners:
        cuts.append(post(x,y,-16.,-10.,1.68))
    return one(g.cut(*cuts))
def upper_slot():
    # Equivalent thread volume in the R2 bottom slot. Confirm actual hammer-head profile.
    prof=[(-4.95,27.),(4.95,27.),(4.95,27.78),(2.42,30.31),(-2.42,30.31),(-4.95,27.78)]
    main=tr.poly('YZ',prof,-2.9,2.9,.12)
    return one(main.fuse(stadium(-2.9,2.9,-2.85,2.85,26.45,27.7,.5)).cut(post(0,0,26.,31.,2.02)))
@lru_cache(None)
def arm3(k):
    if k==1:return one(arm3(0).mirror('XZ'))
    rear=k==2
    blank=tr.shell(rear,1.55)
    # Preserve factory Z block datums and the T8 flange seat. Remove closed print cavities.
    rootblock=blank.intersect(box(-130,-43.5,-60,60,-31.,16))
    boss=stadium(-44.5,61,-18.65,18.65,-34.5,-28.,2.8)
    transition=tr.poly('XZ',[(-47,-31),(-43.5,-34.5),(-39.,-34.5),(-39.,-28.3),(-47,-28.3)],-15,15)
    ribs=[]
    for sign in [-1,1]:
        lo,hi=sorted((sign*14.6,sign*18.65))
        for profile in [[(-45.,-29.),(-45.,7.8),(-33.,-4.2),(-28.5,-4.2),(-28.5,-29.)],
                        [(45.5,-29.),(45.5,-7),(50.,-7),(58.,-19.),(58.,-29.)],
                        [(-33.,-30.),(-33.,-23.5),(-21.,-20.),(42.,-20.),(49.,-24.),(49.,-30.)]]:
            ribs.append(tr.poly('XZ',profile,-hi,-lo))
    g=one(rootblock.fuse(boss,transition,*ribs))
    tools=tr.hardware(rear)
    cuts=[tools[0]]+tools[9:]
    x,y=tr.nut(rear)
    cuts.append(post(x,y,-36.,-31.,11.65))
    for j in range(4):
        theta=math.pi*j/2-(0 if rear else tr.ANG)
        cuts.append(post(x+8.1315*math.cos(theta),y+8.1315*math.sin(theta),-35.,-23,1.52))
    for x in screwxs:cuts.append(post(x,0,-35,-27,1.52))
    for x in [-19.5,6,31.5]:
        for s in [-1,1]:
            cuts.append(stadium(x-9,x+9,10*s-3.15,10*s+3.15,-36,-27,3))
    if rear:
        cuts.append(stadium(-69,-49,-11.5,11.5,-32,18,4))
    return one(g.cut(*cuts))
@lru_cache(None)
def cartridge3():
    rail,block=vendor()
    p=[('MGN12 100 rail',rail.translate((0,0,-3)),steel,'guide')]
    for i,x in enumerate(screwxs):p.append(('Rail M3x8 '+str(i+1),screw(x,0,-24.5,8),gun,'guide'))
    p+=[('MGN12C short',block.translate((0,0,-3)),gun,'slide'),('Bearing saddle',shoe(),ocean,'slide')]
    for i,(x,y) in enumerate(corners):p.append(('Foot M3x6 '+str(i+1),screw(x,y,-11.8,6),steel,'slide'))
    p.extend([('Swing bracket',rocker(),warm,'rock'),('Eye pin D4 L12 M3',shoulder(12,-8.75),gun,'rock'),
              ('SA4 inner ball',ball(),nickel,'rock')])
    for i in [-1,1]:
        for label,g,color,m in [
           ('694ZZ 4x11x4',bearing(),nickel,'slide'),('Ring shim 0.5',tube(13.3,13.8,3,2.03),steel,'rock'),
           ('Ring shim 0.2',tube(13.8,14.,3,2.03),warm,'rock'),('Head shim 0.5',tube(18.,18.5,3,2.03),steel,'rock'),
           ('Pivot D4 L4 M3',shoulder(4,-18.5).rotate(zero,Z,180),gun,'rock')]:
            p.append((label+(' A' if i==1 else ' B'),turned(g,i),color,m))
    p.extend([('SA4T-K M4 RH',eye(),steel,'stud'),('M4 flanged jam nut',jam(),gun,'stud')])
    return p
def station(k):
    r=[('Machined arm',arm3(k),alu,'guide'),*cartridge3(),('2020 M4 slot nut',upper_slot().rotate(zero,Z,(90 if k==2 else 0)-angles[k]),steel,'stud')]
    return r
def rot(k):return Rotation.from_euler('z',angles[k],degrees=True).as_matrix()
def roll(k,R):
    n=rot(k).T@R[:,2]
    return math.degrees(math.atan2(n[0],n[2]))
def positioned(k,R,T,S):
    ang=roll(k,R)
    for n,g,c,m in station(k):
        if m=='rock':g=g.rotate(zero,Y,ang)
        g=placed(g,k)
        if m=='stud':g=moving(g,R,T)
        else:g=g.translate(tuple(S if m!='guide' else [0.,0.,S[2]]))
        yield n,g,c,m
def pairs(ls,eps=.0001):
    b=np.array([bounds(g) for n,g,c,m in ls])
    for j,(na,a,ca,ma) in enumerate(ls):
        mask=((b[:j,1]>b[j,0]+.0001)&(b[:j,0]<b[j,1]-.0001)).all(1)
        for i in np.flatnonzero(mask):
            name,g,c,m=ls[i]
            v=overlap(a,g)
            if v>eps:yield (na,name,round(v,5))
if __name__=='__main__':
    for k in [0,2]:
        group=station(k)
        print('arm',k,bounds(group[0][1]),group[0][1].Volume(),len(group),flush=True)
        print('intersections',list(pairs(group)),flush=True)
