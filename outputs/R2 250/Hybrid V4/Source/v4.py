"""HevORT-inspired V4 study for Trident R2 250.
At level the fork pin is the origin. X points along the bed rail toward centre, Z up.
All units mm. Taps are major diameter proxies. Pin and bushing references are nominal.
"""
from library import *
import inverted as kin
import csv,json
X=(1,0,0);Y=(0,1,0)
here=Path(__file__).resolve().parent.parent
out=here/'CAD'
P,B,C,H=120.,85.,100.,43.
cen,eyes,U=kin.geometry(P,B,C,H)
V=np.cross(kin.Z,U)
ang=np.degrees(np.arctan2(U[:,1],U[:,0]))
steel='bac9d2';smoke='405268';fork='304458';blue='0a8a90';copper='ce8f43';iron='5d7586';black='2c3846';orange='ec913d'
CART=42.5
RAIL=32.5
DECK=27.
face=DECK-13
def compute(t,h,z=0):
    R,O,dz,slide,_,_=kin.calc(t,h,z,P,B,C,H)
    Fx=U@R.T
    err=(V*Fx).sum(1)
    Fy=V-Fx*err[:,None];Fy/=np.linalg.norm(Fy,axis=1)[:,None]
    Q=np.array([np.stack([x,y,np.cross(x,y)],axis=1)@basis(i).T for i,(x,y)in enumerate(zip(Fx,Fy))])
    return R,O,dz,slide,Q,np.degrees(np.arcsin(err))
def basis(i):return np.array([U[i],V[i],kin.Z]).T
def sv(i):return cq.Shape.importBrep('cache/%d.brep'%i)
def br(i):return moving(sv(i).translate(tuple(-eyes[0])),basis(0).T,np.zeros(3))
def turn(g,d=90):return g.rotate(zero,Z,d)
def flip(g):return g.rotate(zero,X,180)
def put(g,k):return turn(g,ang[k]).translate(tuple(eyes[k]))
def bevel(s,a=.3):return one(cq.Workplane(obj=s).edges('>Z or <Z').chamfer(a).val())
def ann(a,b,ri,ro):return one(ax(a,b,0,0,ro).cut(ax(a-1,b+1,0,0,ri)))
def ring(a,b,ri,ro):return one(post(0,0,a,b,ro).cut(post(0,0,a-1,b+1,ri)))
def nut(a,b,af,r):
    m=cq.Workplane('XY',origin=(0,0,a)).polygon(6,2*af/math.sqrt(3)).extrude(b-a).edges('>Z or <Z').chamfer(.28).val()
    return one(m.cut(post(0,0,a-1,b+1,r)))
def socket(a,b,rad,head,ht,key):
    headg=cq.Workplane(obj=post(0,0,b,b+ht,head)).edges('>Z').chamfer(.19).val()
    keyhole=cq.Workplane('XY',origin=(0,0,b+ht*.44)).polygon(6,key*2/math.sqrt(3)).extrude(ht).val()
    return one(headg.fuse(post(0,0,a,b,rad)).cut(keyhole))
def down(x,y,seat,L,r=1.48,d=2.75,ht=3.,key=2.5):
    return flip(socket(-L,0,r,d,ht,key)).translate((x,y,seat))
def pin(axisx=True):
    # ISO 7379 D8/25 M6, or D6/25 M5
    r,sh,hh,hexaf,thread,t=((3.975,6.5,5.5,4.,2.974,11) if axisx else (2.98,5.,4.5,3.,2.47,9))
    g=socket(0,25,r,sh,hh,hexaf)
    return one(g.fuse(post(0,0,-t,0,thread))).rotate(zero,Y if axisx else X,90)
def rod():
    head=cq.Workplane(obj=ax(-3.375,3.375,0,0,9)).edges('%Circle').fillet(.72).val()
    stem=tr.poly('YZ',[(5.6,5.4),(10,4.8),(15,5),(15,-5),(10,-4.8),(5.6,-5.4)],-3.375,3.375,.6)
    g=head.fuse(stem).clean()
    g=turn(g,-90)
    cone=cq.Solid.makeCone(4.5,6.5,3.5,(10,0,0),X)
    sh=ax(13.5,30.,0,0,6.5).cut(box(15,27,5.5,8,-8,8),box(15,27,-8,-5.5,-8,8))
    return one(g.fuse(cone,sh).cut(sphere(6.375).rotate(zero,X,90),turn(ax(-10,10,0,0,5.59)),ax(17.7,31,0,0,3.005)))
def eyeBall():return one(sphere(6.35).rotate(zero,X,90).intersect(box(-9,9,-4.5,4.5,-9,9)).cut(turn(ax(-9,9,0,0,3.005))))
def eyeGroup():
    yield 'PHS6 M6 RH',rod(),steel,'eye'
    yield 'Roll shoulder D8 L25 M6',pin().translate((30.,0,0)),iron,'eye'
    yield 'PHS6 inner ball',eyeBall(),copper,'z'
    yield 'Cross pin D6 L25 M5',pin(False).translate((0,12.,0)),iron,'z'
    yield 'Cross pin M5 locknut',nut(13,18,8,2.51).rotate(zero,X,-90),steel,'z'
    for sign in (-1,1):
        yield 'Eye spacer 6x9x2',turn(ann(4.5,6.5,3.05,4.5),90*sign),steel,'z'
        yield '8x10x10 bronze bush',ann(30.55,40.55,4.01,5.) if sign==-1 else ann(44.45,54.45,4.01,5.),copper,'block'
        a=30 if sign==-1 else 54.5
        yield 'Roll thrust shim 8x14x0.5',ann(a,a+.5,4.07,7),steel,'eye'
def shoe():
    base=bevel(stadium(23.7,61.3,-14,14,face-5,face,1.5),.25)
    for a in (23.7,52.3):
        for sign in (-1,1):
            lo,hi=sorted((11*sign,21*sign))
            base=one(base.fuse(bevel(stadium(a,a+9.,lo,hi,face-5,face,1.5),.3)))
    boss=ax(30.55,54.45,0,0,8.0)
    web=box(30.55,54.45,-7.4,7.4,0,face-2)
    holes=[ax(28,56,0,0,5.)]
    for x,y in corners:
        holes+=[post(CART+x,y,face-7,face+1,1.69),post(CART+x,y,-11,face-5,3.05)]
    return one(base.fuse(boss,web).cut(*holes))
@lru_cache(None)
def adapter(k):
    # Lower plate and support feet. Front straddles F, rear bridges the cable stay.
    mounts=[]
    if k<2:
        a=math.radians(ang[0]);s=1 if k==0 else -1
        mounts=[(d*math.cos(a),-s*d*math.sin(a)) for d in (24.,56.)]
        plate=stadium(-20.,85.,-15.,15.,DECK,DECK+6,3.)
        # Web is aligned with the front cross-member.
        foot=turn(stadium(12.,68.,-8.5,8.5,DECK,H,4.),-s*ang[0])
        wing=turn(stadium(5.,68.,-9.5,9.5,DECK,DECK+6,4.),-s*ang[0])
        g=one(plate.fuse(wing,foot))
    else:
        mounts=[(-20.,0.),(108.,0.)]
        g=one(stadium(-29.,117,-15.,15.,DECK,DECK+6,3.).fuse(*[stadium(x-9,x+9,-8.,8.,DECK,H,2.) for x,y in mounts]))
    for x in (-15.,81.):
        for sign in [-1,1]:
            lo,hi=sorted((11*sign,22*sign))
            g=one(g.fuse(stadium(x-4.5,x+4.5,lo,hi,DECK,DECK+6,2.)))
    return g,mounts
def holesPlate(k):
    g,m=adapter(k)
    holes=[post(x,y,DECK-1,H+1,2.64)for x,y in m]+[post(x,y,DECK-1,DECK+5,4.45)for x,y in m]
    holes+=[post(x,0,DECK-1,DECK+6.01,1.515) for x in (-5,20,45,70)]
    holes+=[post(x,y,DECK-1,DECK+6.01,1.515)for x in (-15.,81.)for y in (-18,18)]
    return one(g.cut(*holes))
def stopParts():
    for x in [-15.,81.]:
        for y in [-18,18]:
            yield 'Travel bumper 3x6x12',ring(DECK-12.,DECK,1.61,3.).translate((x,y,0)),orange,'bed'
            yield 'Stop M3x16',down(x,y,DECK-12.,16),iron,'bed'
def track():
    r,b=vendor()
    yield 'MGN12 rail 100',flip(r).translate((RAIL-8.5,0,DECK-25)),steel,'bed'
    yield 'MGN12C carriage',flip(b).translate((CART,0,DECK-25)),iron,'block'
    yield 'Roll carrier',shoe(),blue,'block'
    for x,y in corners:yield 'Carrier M3x8',down(x+CART,y,face-5,8),steel,'block'
    for x in [-5,20,45,70]:yield 'Rail M3x8',down(x,0,DECK-3.5,8),iron,'bed'
    yield from stopParts()
def mountParts(k):
    yield 'Guide bridge',holesPlate(k),smoke,'bed'
    for j,(x,y)in enumerate(adapter(k)[1]):
        yield 'Bridge M5x16',down(x,y,DECK+5,16,2.47,4.25,5,4),steel,'bed'
        off=90 if k==2 else 0
        g=sv(166).translate((315.,-70.8,315.))
        yield '2020 M5 slot nut',turn(g,off-ang[k]).translate((x,y,H)),steel,'bed'
@lru_cache(None)
def root4(k):
    if k==1:return one(root4(0).mirror('XZ'))
    rear=(k==2)
    dx=20. if rear else 0.
    # Old pivot at -340. Shift stock root relative to the new lower pin height.
    root=tr.shell(rear,1.55).intersect(box(-135,-39,-60,60,-34,16))
    root=root.cut(*tr.hardware(rear)).translate((-dx,0,H-25))
    # taper root toward low fork. Retain T8 cartridge and MGN9H mounting faces.
    forms=[(-135,40),(-77-dx,40),(-48-dx,15.),(-34-dx,7.),(-34-dx,-15),(-135,-15)]
    roof=tr.poly('XZ',forms,-48,48)
    root=one(root.intersect(roof))
    neck=tr.poly('XZ',[(-42-dx,-13),(-20,-13),(-11,-8),(-11,4),(-34-dx,7),(-42-dx,8)],-14,14)
    if rear:neck=neck.cut(stadium(-82,-32,-8,8,-15,16,4.))
    wings=[]
    for v in [-1,1]:
        a,b=sorted([6.5*v,13*v])
        wings+=[tr.poly('XZ',[(-18.,-10),(-4.5,-7.5),(0.,-7.5),(0.,7.5),(-9.,6.0),(-18,4.)],-b,-a),turn(ax(a,b,0,0,7.5))]
    g=root.fuse(neck,*wings)
    return one(g.cut(turn(ax(-20,20,0,0,3.12)),box(-10.8,10,-6.5,6.5,-17.,16.)))
@lru_cache(None)
def station(k):return [('Z fork',root4(k),fork,'z'),*eyeGroup(),*track(),*mountParts(k)]
def hits(group):
    b=np.array([bounds(g)for n,g,c,m in group])
    for j,(n,g,c,m)in enumerate(group):
        for i in np.flatnonzero(((b[:j,1]>b[j,0]+1.e-4)&(b[:j,0]<b[j,1]-1.e-4)).all(1)):
            other,sh,_,k=group[i];v=overlap(g,sh)
            if v>1.e-4:yield (j,n,i,other,round(v,5))
if __name__=='__main__':
    for k in (0,1,2):
        gs=station(k)
        print(k,len(gs),bounds(gs[0][1]),list(hits(gs)),flush=True)
