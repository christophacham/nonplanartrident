src=open('../Simple/simple.py').read()
src=src[:src.index('def leaf():')]+'''# Nominal rod axes maintain the original ball datum. Seat centres are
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
''' + src[src.index('def endcap():'):]
src=src.replace("box(61.15,88,-5.,5.,-11.85,-8.85)","box(61.15,88,-4.9,4.9,ZLOW+.2,ZMAG-.2)").replace("for y in [-5,5]:yield","for y in [-HALF,HALF]:yield").replace("magnet('80')","bar()")
open('simple.py','w').write(src)
