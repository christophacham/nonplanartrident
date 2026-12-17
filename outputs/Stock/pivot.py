from refs import *
from motion import *
P,D=geo(76,85,103,0)
BED=64.
PRINT=BED+8.6
MOUNTS=[(-120.,-85.),(120.,-85.),(0.,120.)]
NUT=np.array([[-162.9964,-123.7985],[162.9964,-123.7985],[.1,194.302]])
BLOC=np.array([[-195.,-135.8],[195.,-135.8],[0.,214.2]])
ZB=10.
LEVEL=45.
ENDS=[(-46.,54.),(-46.,54.),(-26.,54.)]
capXY=13*unit([45,135,225,315])
def move(g,p):return g.translate(tuple(p))
def spin(g,d):return g.rotate((0,0,0),(0,0,1),degrees(atan2(d[1],d[0])))
def at(g,p,d=None):return move(spin(g,d) if d is not None else g,(*p,0.))
def bar(p,q,w,z0,z1):
 u=np.array(q)-p
 return at(box(0.,np.linalg.norm(u),-w/2,w/2,z0,z1),p,u)
def disk(p,r,z0,z1):return tube(*p,z0,z1,r)
def sph(p,r):return cq.Solid.makeSphere(r,(*p,0),(0,0,1),-90,90)
def cuts(s,arr):return one(s.cut(*arr))
def railholes(i):
 a,b=ENDS[i]; n=5 if i!=2 else 4
 return np.arange(n)*20+(a+b-(n-1)*20)/2
def rail(i):
 a,b=ENDS[i]
 s=box(a,b,-4.5,4.5,24.5,31.)
 holes=[]
 for x in railholes(i):
  holes+=[tube(x,0,24,32,1.75).fuse(tube(x,0,24,28,3))]
 for y in [-4.67,4.67]:holes.append(along(a-1,b+1,y,26.7,1.03))
 return cuts(s,holes)
def block():
 s=rounded(-14.95,14.95,-10,10,21,29,.9).cut(box(-16,16,-4.62,4.62,24.39,30))
 for y in [-4.68,4.68]:s=s.fuse(along(-13,13,y,26.7,.91))
 return cuts(s,[tube(x,y,20,24,1.5) for x in [-5,5] for y in [-7.5,7.5]])
def pin(x,y,seat,run,r=2.7,head=1.6):
 # run positive extends up
 end=seat+run
 shank=tube(x,y,min(end,seat),max(end,seat),1.5)
 top=seat-np.sign(run)*head
 body=tube(x,y,min(top,seat),max(top,seat),r)
 key=cq.Workplane('XY',origin=(x,y,top)).polygon(6,2.31).extrude(np.sign(run)*1.05).val()
 return one(shank.fuse(body).cut(key))
RADIUS=8.15
BOTTOM=-45.
FRONT=260.
def cap():
 a=tube(0,0,0,5.,18).cut(sph([0,0],RADIUS),tube(0,0,-1,6,7.48))
 return cuts(a,[tube(x,y,-1,7,1.7) for x,y in capXY])
def lower(i):
 p=P[i];n=NUT[i];q=BLOC[i]
 rear=i==2
 low=ZB-(19.95 if rear else 15.95)
 if rear:
  boss=box(-21,21,179.5,214.2,BOTTOM,ZB+14)
 else:
  boss=box(-205,-147,-135.8,-109.5,BOTTOM,ZB+14) if i==0 else box(147,205,-135.8,-109.5,BOTTOM,ZB+14)
 d=(n-p)/np.linalg.norm(n-p)
 # tapered web, lowers to pass under outer ends of the inverted rails
 l=np.linalg.norm(n-p)
 shoulder=at(cq.Workplane('XZ').polyline([(0,BOTTOM),(l,BOTTOM),(l,9 if rear else 7),(l-11,9 if rear else 7),(l-27,-2),(0,-2)]).close().extrude(21,both=True).val(),p,d)
 a=one(boss.fuse(shoulder,disk(p,19,BOTTOM,0)))
 h=[disk(n,5.6,low-1,40),disk(n,13.6,BOTTOM-1,low)]
 h+=[disk(n+v,2.05,low-1,low+7.5) for v in 8.1315*unit([0,90,180,270])]
 h+=[disk(p+xy,1.7,BOTTOM-1,2) for xy in capXY]
 a=cuts(a,h+[sph(p,RADIUS)])
 for x in (q[0]-7.5,q[0]+7.5):
  for z in (ZB-8,ZB+8):
   dr=(0,-1 if rear else 1,0)
   a=a.cut(cq.Solid.makeCylinder(1.7,10,(x,q[1]-dr[1],z),dr),cq.Solid.makeCylinder(3.25,42,(x,q[1]+dr[1]*7,z),dr))
 return one(a)
def hexnut(x,y,z):
 return cq.Workplane('XY',origin=(x,y,z)).polygon(6,6.35).extrude(4).val().cut(tube(x,y,z-1,z+5,1.5))
def carriage(i):
 yield 'Printed Z arm',lower(i),'navy'
 yield 'Captive ring',at(cap(),P[i]),'teal'
 for x,y in capXY+P[i]:yield 'Through screw',pin(x,y,5,-55,2.75,3.),'steel'
 for x,y in capXY+P[i]:yield 'Locknut',hexnut(x,y,BOTTOM-4),'gold'
 for j in range(27,37):
  f=ref(16+37*i+j)
  yield ('T8 brass nut' if j==[27,36,36][i] else 'Z guide block'),move(f,(0,0,ZB-36.35)),'gold' if j==[27,36,36][i] else 'slate'
 low=ZB-(19.95 if i==2 else 15.95)
 for x,y in NUT[i]+8.1315*unit([0,90,180,270]):yield 'Nut screw',pin(x,y,low-4,10),'dark'
 for x,y in NUT[i]+8.1315*unit([0,90,180,270]):yield 'Heatset insert',tube(x,y,low,low+5.7,2.05).cut(tube(x,y,low-1,low+7,1.5)),'gold'
 for x in [-7.5,7.5]:
  for z in [ZB-8,ZB+8]:
   f=pin(x,0,7,-10)
   yield 'Z block screw',move(f.rotate((0,0,0),(1,0,0),90 if i==2 else -90),(*BLOC[i],z)),'steel'
def ball():
 return one(sph([0,0],8).cut(tube(0,0,7.,10,10),tube(0,0,-2,9,2.5)))
def adapter():
 a=rounded(-10,10,-12,12,17,26,2.5)
 return cuts(a,[tube(0,0,16,27,2.65),tube(0,0,20.75,27,4.5)]+[tube(x,y,16,27,1.65) for x in (-5,5) for y in (-7.5,7.5)])
def studparts():
 yield 'Threaded ball',ball(),'gold'
 yield 'M5 sleeve',tube(0,0,7,17,3.5).cut(tube(0,0,6,18,2.6)),'steel'
 yield 'M5 pivot bolt',pin(0,0,20.75,-20,4.25,5),'slate'
 yield 'Printed block adapter',adapter(),'teal'
 yield 'MGN9C block',move(block(),(0,0,5)),'slate'
 for x in [-5,5]:
  for y in [-7.5,7.5]:yield 'Block screw',pin(x,y,17,12),'dark'
def slotbar(length):
 # Based on the stock Trident export, nominal 6 mm slot and 2 mm lips.
 v=[(-10,10),(-3,10),(-3,8),(-6,8),(-6,7.06),(-2.94,4),(2.94,4),(6,7.06),(6,8),(3,8),(3,10),(10,10)]
 side=np.array(v[:-1]);allv=[]
 for i in range(4):
  allv+=list(map(tuple,side))
  side=side[:,::-1]*[1,-1]
 s=cq.Workplane('YZ').polyline(allv).close().extrude(length).val().cut(along(-1,length+1,0,0,2.1))
 return one(s)
def slotnut(z,rev=False):
 a=cq.Workplane('YZ').polyline([(-5.3,0),(5.3,0),(5.3,.8),(2.85,3.25),(-2.85,3.25),(-5.3,.8)]).close().extrude(5,both=True).val().cut(tube(0,0,-1,5,1.5))
 return move(a.rotate((0,0,0),(1,0,0),180) if rev else a,(0,0,z))
def platform():
 for j in range(10):
  yield ['Spring sheet','Bed screw','Magnetic sheet','Ground screw','Thermal fuse','MIC6 bed','Bed screw','Fuse screw','Bed screw','Heater'][j],move(ref(j),(0,0,BED-37.1)),{0:'slate',5:'alu',9:'rust',4:'rust'}.get(j,'dark')
 xaxis=np.array([1.,0.]);yaxis=np.array([0.,1.])
 front=move(slotbar(FRONT),(-FRONT/2,-85,46))
 front=front.cut(cq.Solid.makeCylinder(3.675,22,(0,-96,46),(0,1,0)))
 yield 'Front 2020',front,'slate'
 stem=move(spin(slotbar(232),yaxis),(0,-75,46)).cut(cq.Solid.makeCylinder(2.5,14,(0,-76,46),(0,1,0)))
 yield 'Stock 232 stem',stem,'slate'
 yield 'Centre joint bolt',move(tube(0,0,-2.5,0,4.25).fuse(tube(0,0,0,12,2.5)).rotate((0,0,0),(1,0,0),-90),(0,-77,46)),'gold'
 for i,(p,d) in enumerate(zip(P,D)):
  u=MOUNTS[i]
  yield 'Standoff '+LABELS[i],disk(u,5,56,BED).cut(disk(u,1.7,55,BED+1)),'gold'
  yield 'Bed slot nut',at(slotnut(54,True),u,yaxis if i==2 else xaxis),'steel'
  yield 'Guide '+LABELS[i],move(at(rail(i),p,d),(0,0,5)),'steel'
  for x in railholes(i):
   yield 'Rail screw',at(pin(x,0,33,8,2.75,3),p,d),'dark'
   yield 'Rail slot nut',at(slotnut(38),p+x*d,d),'gold'
if __name__=='__main__':
 import pickle
 groups=[list(platform())]+[list(carriage(i)) for i in range(3)]+[list(studparts())]
 for j,l in enumerate(groups):
  for i,(label,g,c) in enumerate(l):
   if not g.isValid():print('invalid',j,i,label)
   if i<2 or g.Volume()>4500:print(j,i,label,round(g.Volume()),bbox(g))
   for n,(s,t,_) in enumerate(l[:i]):
    if j==0 and i<10 or j!=0 and j!=4 and 10<=i<20 and 10<=n<20:continue
    u,v=bbox(g),bbox(t)
    if (u[3:]<=v[:3]+.0001).any() or (v[3:]<=u[:3]+.0001).any():continue
    v=g.intersect(t).Volume()
    if v>.05: print('intersect',label,s,i,n,round(v,2),flush=True)
 for j,l in enumerate(groups):
  for i,(label,g,c) in enumerate(l):g.exportBrep('cache/g%d-%d.brep'%(j,i))
 import json
 json.dump([[(n,c) for n,g,c in l] for l in groups],open('cache/list.json','w'))
