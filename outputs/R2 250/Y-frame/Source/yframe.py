"""Trident 250 V4 Y frame. Datum and dimensions in mm. V4 axes and heights are retained."""
import verify as v
from verify import *
import os
here=Path(__file__).resolve().parent.parent
out=here/'CAD'
hubcol='e99d42'; anod='354858'; accents='188e92'; alu='abbcc9'; brass='d19648'; chrom='c0ccd1';coating='375b70'
R0=math.hypot(P,B)
LENS=(155,155,125)
RADS=(R0,R0,100.)
BORES=(R0,R0,120.)
START=15.
anglesOut=[float(a+180)%360 for a in ang]
DROP=16.
# Two identical front tabs on the hub, shorter rear tab leaves the cable rail clear
hubHoles=((26.,53.),(26.,53.),(25.,41.))
sideholes=(12.,59.)
def central(g):return g.translate(tuple(cen))
def localYZ(s):return s.rotate(zero,X,90)
def topScrew(x,y,z,L=12,r=2.47,cap=4.75,ht=2.75,key=3):
    shaft=post(x,y,z-L,z,r)
    head=cq.Workplane(obj=post(x,y,z,z+ht,cap)).edges('>Z').fillet(ht*.50).val()
    return one(head.fuse(shaft).cut(cq.Workplane('XY',origin=(x,y,z+ht*.32)).polygon(6,key*2/math.sqrt(3)).extrude(ht+1).val()))
@lru_cache(None)
def slot(size,up):
    if size==5:
        g=sv(166).translate((315,-70.8,315))
        return flip(g) if up else g
    g=sv(162).translate((315,-70.8,295))
    return g if up else flip(g)
def tubeZ(x,y,z1,z2,ri,ro):return ring(z1,z2,ri,ro).translate((x,y,0))
@lru_cache(None)
def extrusion(k):
    # Use only clean, undrilled stock from the R2 upright profile, along X.
    L=LENS[k]
    donor=sv(158).intersect(box(-210,-180,106,106+L,-319,-290))
    g=turn(donor.translate((195,-106,315)),-90)
    return one(g).translate((RADS[k]-START-L,0,27))
@lru_cache(None)
def hub():
    # One flat plate with seven through cuts. No threaded holes.
    g=post(0,0,0,6,25)
    cuts=[post(0,0,-1,7,10)]
    for d,(a,b)in zip(anglesOut,hubHoles):
        w=9. if b==41. else 12.5
        h=stadium(0,b+8.5,-w,w,0,6,6.5 if b==41. else 7.5)
        g=one(g.fuse(turn(h,d)))
        cuts += [turn(post(x,0,-1,7,2.75),d) for x in (a,b)]
    # Round the six re-entrant edges where the lugs join the centre.
    w=cq.Workplane(obj=g)
    ev=[e for e in w.edges('|Z').vals() if 24.99<math.hypot(e.Center().x,e.Center().y)<25.01]
    if ev:g=w.newObject(ev).fillet(5.0).val()
    return one(g.cut(*cuts))
def hubset():
    yield 'Hub - 6 mm plate',central(hub().translate((0,0,47))),hubcol,'bed',-1
    for k,d in enumerate(anglesOut):
        for x in hubHoles[k]:
            for name,g,col in [('M5x12 button',topScrew(0,0,54),iron),('M5 washer 1',ring(53,54,2.66,5),chrom),('Hub M5 nut',slot(5,True).translate((0,0,47)),alu)]:
                yield labels[k]+' '+name,central(turn(g.translate((x,0,0)),d)),col,'bed',-1
# Slim side strips avoid the need for milled flanges beneath each rail
@lru_cache(None)
def cheek():
    pts=[(-17.5,12),(-12,12),(-12,28),(-4,33),(4,33),(6,30.5),(19,30.5),(21,33),(50,33),(52,30.5),(66,30.5),(68,33),(71,33),(78,28),(78,12),(84.,12),(84.,38),(76,43.5),(-9,43.5),(-17.5,38)]
    g=tr.poly('XY',pts,0,3,1.5)
    cuts=[post(x,37.,-1,4,2.7) for x in sideholes]
    cuts.append(stadium(22,49,35.75,40.75,-1,4,2.45))
    return one(g.cut(*cuts))
def cheekSet(k):
    for sign in [-1,1]:
        # Normal of the plate points inwards on the positive side
        yield 'Limit strip',localYZ(cheek()).translate((0,19 if sign>0 else -16,0)),accents,'bed'
        def side(g):return g.rotate(zero,X,-sign*90)
        for x in sideholes:
            nutg=side(slot(5,True)).translate((x,sign*10,37))
            yield 'Limit slot nut M5',nutg,alu,'bed'
            yield 'Offset 6 mm',side(tubeZ(x,0,10,16,2.65,5)).translate((0,0,37)),chrom,'bed'
            thick=6. if k==2 and sign<0 else 0.
            yield 'M5x'+str(int(14+thick))+' side button',side(topScrew(x,0,19+thick,14+thick)).translate((0,0,37)),iron,'bed'
def mountset(k):
    x=RADS[k]-BORES[k]
    yield '2020 slot 6 L'+str(LENS[k]),extrusion(k),anod,'bed'
    yield 'Bed slot nut M3',slot(3,True).translate((x,0,47)),chrom,'bed'
    g=tubeZ(x,0,47,71,2.10,5)
    yield 'Stand-off L24',one(cq.Workplane(obj=g).edges('%Circle').chamfer(.28).val()),brass,'bed'
    yield 'Bed screw M3x32',socket(42.350035,74.350035,1.485,2.75,3,2.5).translate((x,0,0)),steel,'bed'
    for x in (-5.,20.,45.,70.):
        yield 'Rail slot nut M3',slot(3,False).translate((x,0,27)),steel,'bed'
    yield from cheekSet(k)
def mech(k):
    for n,g,c,m in station(k):
        if n.startswith(('Bridge M5','2020 M5','Guide bridge','Travel bumper','Stop M3')):continue
        yield n,g,c,m
def rearblock():
    g=stadium(-205.,-185.,206.15,279.,-311.,-298.,1.5)
    holes=[post(-195,275.8,-313,-296,5.35)]
    for y in [221.,253.]:
        holes +=[post(-195,y,-312,-297,2.7)]
    for y in [210.4384,270.3884]:holes.append(ax(-206,-199.65,y,-305,2.535))
    for y in [250.,273.]:
        holes.extend([ax(-190.3,-184,y,-305,1.53),box(-186.4,-184.,y-3.,y+3.,-307.95,-302.05)])
    return one(g.cut(*holes))
def hanger():
    # Left side mounting face is x=-214. Uses the two stop-strip mounting screws.
    part=sv(164).intersect(box(-270,-231,166,285,-330,-305))
    plate=stadium(-236,-214,187,205,-320,-315,2.0)
    flange=box(-220,-214,189,251,-327,-314.)
    rib=tr.poly('XY',[(-254.,182.),(-217,185.),(-214.,243.),(-220.,243.),(-224.,208.),(-252.,220.)],-320.,-315.,1.8)
    slot=tr.poly('XY',[(-249.5,194),(-224.,194),(-225.,203),(-249.5,212)],-324,-314,2.)
    g=one(part.fuse(plate,flange,rib))
    cuts=[slot]
    for y in [243.8,196.8]:
        cuts +=[ax(-221.,-212.,y,-321.,2.67),ax(-233.,-220.,y,-321.,5.3)]
    return one(g.cut(*cuts))
def extras():
    yield 'Upper accessory bar',rearblock(),coating,'bed',-1
    for y in (221,253):
        yield 'Accessory M5x18',topScrew(-195,y,-298,18),iron,'bed',-1
        yield 'Accessory T nut',turn(slot(5,True)).translate((-195,y,-311)),alu,'bed',-1
    yield 'Loom stay',hanger(),'345469','bed',-1
def common():
    omit={29,34,36,48,50,51,56,63,66,71,75,76,79,80,87,90,97,98,99,101,103,104,106,110,111,112,113,115,117,123,157,158,159,160,161,162,164,167,168,172,173,180,203,204,225,230}
    for n,g,c,m,k in baseParts():
        i=int(n.rsplit('R',1)[1])
        if i in omit:continue
        if i in (35,64,81,133,229,234):c='af7542' if i in (35,64,229) else '238e90'
        if i in (21,26,96,124,212,226):c='f08731'
        if i==147:c=anod
        yield (n,g,c,m,k)
@lru_cache(None)
def everything():
    group=[*hubset(),*extras()]
    for k in range(3):
        for n,g,c,m in [*mountset(k),*mech(k)]:
            group.append((labels[k]+' '+n,put(g,k),c,m,k))
    return group+list(common())
def checks(group):
    boxes=np.array([bounds(g)for n,g,c,m,k in group])
    for j,(n,g,c,m,k)in enumerate(group):
        candidate=np.flatnonzero(((boxes[:j,1]>boxes[j,0]+.0001)&(boxes[:j,0]<boxes[j,1]-.0001)).all(1))
        for i in candidate:
            name,b,w,h,t=group[i]
            if ' R' in name and ' R' in n and name.split(' R')[-1].isdigit() and n.split(' R')[-1].isdigit():continue
            if k==t and k>=0 and i>=25 and j>=25 and ((name[3:].startswith(('Z fork','PHS6','Roll shoulder','Cross pin','Eye spacer','8x10','Roll thrust','MGN12C','Roll carrier','Carrier M3x8'))) and n[3:].startswith(('Z fork','PHS6','Roll shoulder','Cross pin','Eye spacer','8x10','Roll thrust','MGN12C','Roll carrier','Carrier M3x8'))):continue
            val=overlap(g,b)
            if val>.0001:print('overlap',i,name,j,n,round(val,5),flush=True)
if __name__=='__main__':
    group=everything()
    print('bodies',len(group),bounds(hub()),flush=True)
    checks(group)
    print('end check',flush=True)
