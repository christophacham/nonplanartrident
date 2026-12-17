from geometry import *
from functools import lru_cache
def bbox(g):
 b=g.BoundingBox()
 return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],4)
@lru_cache(None)
def ref(i):return cq.Shape.importBrep('../Stock/cache/%d.brep'%i)
def step(g,name):cq.exporters.export(one(g),name+'.step')
def disk(p,r,z0,z1):return tube(*p,z0,z1,r)
def move(g,x,y,z):return g.translate((x,y,z))
def spin(g,k):return g.rotate((0,0,0),(0,0,1),TH[k])
P=np.array([[-120,-85],[120,-85],[0,120]])
def place(g,k):return move(spin(g,k),*P[k],0.)
def unplace(g,k):return move(g,*(-P[k]),0).rotate((0,0,0),(0,0,1),-TH[k])
NUT=np.array([[-162.9964,-123.7985],[162.9964,-123.7985],[.1,194.302]])
BLOC=np.array([[-195.,-135.8],[195.,-135.8],[0.,214.2]])
ZB=-9.
BOTTOM=-31.
TOP=5.
TIP=87.35
# Nominal rod axes maintain the original ball datum. Seat centres are
# inset radially by 0.05 mm to locate the loaded rods on the outboard arc.
HALF=6.30
ZROD=-sqrt(7.5**2-HALF**2)
GAP=0.25
ZMAG=-6.-GAP
ZLOW=-9.60
POCKET=5.2
WINDOW=4.0
LIP=-5.35
RSEAT=1.55
SCALE=(7.5-(RSEAT-1.5))/7.5
def bar():return box(-19.25,60.75,-5.,5.,ZMAG-3,ZMAG)
def leaf():
 a=cq.Workplane('XZ').polyline([(-74,BOTTOM),(-4,BOTTOM),(TIP,-15.8),(TIP,-1.65),(48,-1.65),(29,TOP),(-74,TOP)]).close().extrude(15,both=True).val()
 a=cq.Workplane(obj=a).edges('|X and >Z').fillet(1.4).val()
 # two ledges capture the long edges. Only air between the magnet and ball.
 trench=rounded(-20.6,55.,-9.7,9.7,-4.0,14,3.)
 a=a.cut(trench)
 cut=cq.Workplane("YZ",origin=(-20.6,0,0)).polyline([(-5.4,2),(5.4,2),(5.4,-4.0),(WINDOW,LIP),(-WINDOW,LIP),(-5.4,-4.0)]).close().extrude(75.6).val()
 a=a.cut(cut,box(-19.5,55,-WINDOW,WINDOW,ZMAG-.1,LIP+.1))
 for y in (-HALF,HALF):
  a=a.cut(along(-23.35,89,y*SCALE,ZROD*SCALE,RSEAT),along(54.,89,y,ZROD,1.68))
 a=a.cut(box(-19.5,90,-POCKET,POCKET,ZLOW,ZMAG))
 for y in (-10.5,10.5):a=a.cut(along(TIP-7,TIP+1,y,-8.6,2.05))
 return one(a)
def endcap():
 c=rounded(TIP,TIP+3.0,-15,15,-15.8,-3.05,1.1)
 lip=cq.Workplane("XZ").polyline([(TIP+.2,-3.05),(TIP+5,-5.95),(TIP+5,1),(TIP+.2,1)]).close().extrude(18,both=True).val()
 c=c.cut(lip)
 for y in [-10.5,10.5]:c=c.cut(along(TIP-2,TIP+5,y,-8.6,1.7))
 return one(c.fuse(box(61.15,88,-4.9,4.9,ZLOW+.2,ZMAG-.2)))
def pin(x,y,seat,run):
 # M3 button head
 end=seat+run
 shank=tube(x,y,min(end,seat),max(end,seat),1.5)
 top=seat-np.sign(run)*1.65
 body=tube(x,y,min(top,seat),max(top,seat),2.8)
 key=cq.Workplane('XY',origin=(x,y,top)).polygon(6,2.31).extrude(np.sign(run)*1.05).val()
 return one(shank.fuse(body).cut(key))
def install(i):
 n=NUT[i];q=BLOC[i];rear=i==2
 if rear:
  boss=rounded(-16,16,171,214.2,BOTTOM,TOP,2.0)
 else:
  boss=rounded(-206.4,-146.0,-135.8,-107.,BOTTOM,TOP,2.0)
  boss=boss.cut(rounded(-211,-179,-124,-101,BOTTOM-1,TOP+1,4.0))
  if i==1:boss=boss.mirror('YZ')
 a=one(boss.fuse(place(leaf(),i)))
 # Preserve the flat block mating plane by trimming any inboard edge that passes through it.
 if not rear:a=a.cut(box(-220,220,-200,-135.8,-50,30))
 holes=[disk(n,6.0,BOTTOM-1,15)]
 holes+=[disk(n+v,2.05,BOTTOM-1,BOTTOM+6.8) for v in [[8.1315,0],[-8.1315,0],[0,8.1315],[0,-8.1315]]]
 if rear:holes.append(disk(n,12.55,BOTTOM+8.,15))
 for x in (q[0]-7.5,q[0]+7.5):
  for z in (ZB-8,ZB+8):
   dr=(0,-1 if rear else 1,0)
   holes.extend([cq.Solid.makeCylinder(1.7,10,(x,q[1]-dr[1],z),dr),cq.Solid.makeCylinder(3.25,12 if rear else 60,(x,q[1]+dr[1]*7,z),dr)])
 return unplace(one(a.cut(*holes)),i)
def allbits(k,a):
 yield 'Printed slide',a,'frame'
 for y in [-HALF,HALF]:yield 'Rod 3x110',along(-23,87,y,ZROD,1.5),'guide'
 yield 'Magnet 80x10x3',bar(),'mag'
 yield 'End cap',endcap(),'cap'
 for y in [-10.5,10.5]:
  yield 'Cap screw M3x8',move(pin(0,0,TIP+3,-8).rotate((0,0,0),(0,1,0),90),0,y,-8.6),'fix'
  yield 'Cap insert',along(TIP-5.7,TIP,y,-8.6,2.05).cut(along(TIP-6,TIP+1,y,-8.6,1.5)),'insert'
 for x,y in NUT[k]+np.array([[8.1315,0],[-8.1315,0],[0,8.1315],[0,-8.1315]]):
  yield 'Flange screw M3x10',unplace(pin(x,y,BOTTOM-4,10),k),'fix'
  yield 'Flange insert',unplace(tube(x,y,BOTTOM,BOTTOM+5.7,2.05).cut(tube(x,y,BOTTOM-1,BOTTOM+6,1.5)),k),'insert'
 for x in [-7.5,7.5]:
  for z in [ZB-8,ZB+8]:
   f=pin(x,0,7,-10)
   yield 'Z block screw M3x10',unplace(move(f.rotate((0,0,0),(1,0,0),90 if k==2 else -90),*BLOC[k],z),k),'fix'
 for j in range(27,37):
  nut=j==[27,36,36][k]
  f=ref(16+37*k+j)
  yield ('T8 brass nut' if nut else 'Z block'),unplace(move(f,0,0,BOTTOM-(16.4 if k==2 else 20.4) if nut else ZB-36.35),k),'post' if nut else 'fix'
if __name__=='__main__':
 import sys
 step(endcap(),'Parts/Cap')
 for k in map(int,sys.argv[1:]):
  g=install(k); print('Carriage',k,round(g.Volume()),bbox(g),flush=True);step(g,'Parts/A%d'%k)
  l=list(allbits(k,g))
  for j,(u,s,c) in enumerate(l):
   for h,(name,w,_) in enumerate(l[:j]):
    if h>=21:continue
    a,b=bbox(s),bbox(w)
    if (a[3:]<=b[:3]+.001).any() or (b[3:]<=a[:3]+.001).any():continue
    v=s.intersect(w).Volume()
    if v>.02:print('clash',k,j,u,h,name,round(v,3),flush=True)
