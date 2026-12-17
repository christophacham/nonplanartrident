from workspace import *
from start39 import blank,capsule2,meshgroup,slide,shift,iron,jet,gph,crim,honey,cyan,bright
nx=33.95
cy=26.70
top=102.60
pilot_dia=4.40
guide_dia=3.20
HEIGHT=11.0
PAD=21.02
spy=18.75
hook=(7.0,110.7)
anchor=(33.0,136.7)
r0=np.array([hook[0],spy,hook[1]])
r1=np.array([anchor[0],spy,anchor[1]])
guides=[(11,101),(28,118)]
def seat(g,x,z,y,sign,pilot):
 dia=2.2 if pilot else 2.502
 dep=4.53 if pilot else 4.003
 g=g.cut(cyl((x,y-sign*.1,z),(0,sign,0),dia,dep+.1))
 return g.cut(cyl((x,y-sign*.1,z),(0,sign,0),1.65,5.65)).clean()
def badge(g,y,r):
 return bevelY(g,y,r)
@lru_cache(None)
def post(pilot=False):
 spine=cham(box((0,-9.35,78.8),(6.85,9.35,153),3.85,'|X'),.48,'>X')
 # Flared arch following both rails, rounded shoulders supporting the spring boss.
 w=cq.Workplane('XZ',origin=(0,9.5,0)).moveTo(4.,89.45).lineTo(12.8,89.45)
 w=curve(w,(17,89.45),(18.,91.5),(21.5,95.)).lineTo(39.6,113.1)
 w=curve(w,(41.8,115.30),(43.3,117.9),(43.3,121)).lineTo(43.3,129.7)
 w=curve(w,(43.3,137.8),(39.,142.),(32,142.)).lineTo(13,142)
 w=curve(w,(9.,142.),(8.,145.),(5.5,146.2)).lineTo(4.,146.2)
 web=badge(w.close().extrude(5.5).val(),4.,.42)
 # 5.50 slot for the 5.20 printed journals.
 web=web.cut(capsule2(10.34,100.34,38.894,128.894,3,9,2.75)).clean()
 b=spine.fuse(web).clean()
 for h in (84.9,146.4):b=b.cut(cyl((-1,0,h),X,1.73,10),cyl((6.7,0,h),X,3.35,38))
 # Flat seat below the normal working point, side rail reacts the rearward push.
 a=blank([(5.2,90.85),(12.6,90.85),(15.25,96.25),(5.2,96.25)],8.4,10.1,1.26)
 k=blank([(8.1,92.1),(17.9,92.1),(26.5,96.8),(26.5,101.55),(8.1,101.55)],14.92,3.58,1.7)
 k=badge(k,18.5,.4)
 shelf=blank([(5.15,89.65),(23.55,89.65),(26.45,92.1),(26.45,94.25),(5.15,94.25)],4.0,14.5,1.0)
 b=b.fuse(a,k,shelf).clean()
 b=b.fuse(rc(*anchor,9.1,4.12,5.65)).clean()
 return seat(b,*anchor,14.75,-1,pilot)
@lru_cache(None)
def shoe():
 # A single broad sliding face. Its lower edge clears the lever during the entire stroke.
 w=cq.Workplane('YZ',origin=(12.55,0,0)).moveTo(13.2,103.35).lineTo(19.7,103.35)
 w=curve(w,(21.65,103.35),(22.25,102.3),(23.8,100.75))
 w=w.lineTo(34.2,90.35).threePointArc((35.37,89.47),(37.35,89.10)).lineTo(48.6,89.1)
 w=w.threePointArc((50.86,90.04),(51.8,92.3)).lineTo(51.8,103.5)
 w=w.threePointArc((50.86,105.76),(48.6,106.7))
 w=curve(w,(34.7,106.7),(21.,111.9),(13.2,111.9))
 a=w.close().extrude(PAD-12.55).val()
 return a
@lru_cache(None)
def carriage(pilot=False):
 # Uniform bottom plane for printing. An axial M3 insert drives the screw through a lower guide.
 w=cq.Workplane('XZ',origin=(0,14.75,0)).moveTo(6.55,96.5).lineTo(15.1,96.5)
 w=curve(w,(20.5,96.5),(22.4,95.05),(28.1,95.05)).lineTo(35.15,95.05)
 w=w.threePointArc((36.7763455967,95.7236544033),(37.45,97.35)).lineTo(37.45,107.6)
 w=curve(w,(37.45,114.3),(33.35,122.55),(28.,122.55))
 w=curve(w,(21.7,122.55),(19.,114.95),(12.5,114.95)).lineTo(7.,114.95)
 w=w.threePointArc((2.75,110.7),(3.3,108.61))
 w=curve(w,(5.65,104.8),(4.25,101.2),(4.25,98.8)).threePointArc((4.924,97.174),(6.55,96.5))
 p=w.close().extrude(5.).val()
 # Keep the complete face flat for the slide guide.
 nose=box((28.3,14.08,95.05),(37.45,30.20,top),2.75,'|Z')
 nose=cham(nose,.18,'<Z')
 p=p.fuse(nose).clean()
 # A radiused root beneath the pin socket widens its connection to the slide.
 p=cutEdge(p,1.95,lambda e:e.geomType()=='LINE' and abs(e.Center().x-28.3)<.001 and abs(e.Center().y-14.75)<.001 and e.Length()>5.8)
 # Full width bridge ties pad to socket. The underside sits above the side keeper.
 tie=box((19.9,13.75,102.65),(37.45,21.5,109.55),1.10,'|Y')
 tie=cham(tie,1.0,'>Y')
 gusset=cq.Workplane('YZ',origin=(28.3,0,0)).moveTo(14.25,99.5).lineTo(28.65,99.5).lineTo(28.65,102.0).lineTo(21.45,109.2).lineTo(14.25,109.2).close().extrude(8.95).val()
 p=p.fuse(tie,gusset).clean()

 p=p.fuse(shoe()).clean()
 p=cutEdge(p,1.25,lambda e:e.geomType()=='LINE' and abs(e.Center().x-21.02)<.001 and abs(e.Center().y-14.75)<.001 and e.Length()>6.)
 for x,z in guides:p=seat(p,x,z,9.75,1,pilot)
 p=seat(p,*hook,14.75,-1,pilot)
 # Flat socket-head seat, open driver access and guide. No side port.
 p=p.cut(cyl((nx,cy,top),Z,3.48,29.))
 depth=4.53 if pilot else 4.003
 seat_radius=pilot_dia/2 if pilot else 2.502
 p=p.cut(cyl((nx,cy,top-depth),Z,seat_radius,depth+.5))
 return p.cut(cyl((nx,cy,94),Z,guide_dia/2,6)).clean()
def cap_screw(p,axis,L):
 # DIN 912 M3 simplified thread crest and hex. +axis points out toward the head.
 shaft=cham(cyl((0,0,-L),Z,1.50,L+.06),.2,'<Z')
 head=fil(cyl((0,0,0),Z,2.75,3.),.23,'>Z')
 hole=xy([(2.5/sqrt(3)*cos(j*pi/3),2.5/sqrt(3)*sin(j*pi/3)) for j in range(6)],1.65,2.)
 a=shaft.fuse(head).cut(hole).clean()
 if axis==X:a=a.rotate((0,0,0),Y,90)
 if axis==Y:a=a.rotate((0,0,0),X,-90)
 if axis==(0,-1,0):a=a.rotate((0,0,0),X,90)
 return a.translate(p)
def contactScrew():return cap_screw((nx,cy,top),Z,20.)
def contactInsert():return insert(nx,cy,top-4,True)
def axes():
 return [(loc+' M3 x 12 post screw',cap_screw((6.7,0,z),X,12.),steel) for loc,z in [('Lower',84.9),('Upper',146.4)]]+[('M3 2020 T-nut '+str(i+1),nut(z),gray)for i,z in enumerate([84.9,146.4])]
def makein(x,z,y,dir):return insert(x,y if dir==1 else y-4,z,False)
def guideBush(x=0,z=0):
 # Print on the flange. Screw clamps onto the sleeve and insert, leaving the guide free.
 a=rc(x,z,1.75,3.60,2.0).fuse(rc(x,z,3.69,2.60,6.06)).clean()
 return a.cut(rc(x,z,1,1.625,10)).clean()
def spool(x=0,z=0,outside=False):
 # Two identical printed halves. Flat outer face down. The lips meet inside the spring eye.
 a=rc(x,z,14.75,3.15,3.60).fuse(rc(x,z,18.30,2.,.45)).clean().cut(rc(x,z,14.,1.60,6)).clean()
 return a.mirror('XZ',(0,18.75,0)) if outside else a
def anchorScrew(x,z):return cap_screw((x,22.75,z),Y,12)
@lru_cache(None)
def bodies():
 f=[('station',post(),gph)]+axes()+[('fixed spring insert M3',makein(*anchor,14.75,-1),brass),('spring stud',anchorScrew(*anchor),iron)]
 m=[('shuttle',carriage(),crim),('contact screw',contactScrew(),'A3C3C8'),
 ('moving stud',anchorScrew(*hook),iron),
 ('M3 nose insert',contactInsert(),brass),
 ('M3 spring insert',makein(*hook,14.75,-1),brass)]
 for i,(x,z) in enumerate(guides):
  m.extend([('guide '+str(i+1),cap_screw((x,1.75,z),(0,-1,0),12),gray),('M3 track insert '+str(i+1),makein(x,z,9.75,1),brass),('Printed guide bush '+str(i+1),guideBush(x,z),'82919B')])
 for i in range(2):
  f.append(('Printed top collar '+str(i+1),spool(*anchor,i==1),'909CA6'))
  m.append(('Printed lower collar '+str(i+1),spool(*hook,i==1),'909CA6'))
 return f,m,[]
if __name__=='__main__':
 f,m,d=bodies()
 for l in [f,m,d]:
  for i,(n,g,c) in enumerate(l):
   print(n,g.isValid(),len(g.Solids()),bounds(g))
   for j,(k,b,col) in enumerate(l[:i]):
    v=g.intersect(b).Volume()
    if v>.0002:print('HIT',n,k,v)
 for h in [0.,.5,4.,8.,11.]:
  for n,g,c in m:
   s=g.translate(tuple(slide(h)))
   for k,b,col in f:
    v=s.intersect(b).Volume()
    if v>.0002:print('HIT',h,n,k,v)
   for k,b,col in d:
    v=s.intersect(b.translate((h,0,0))).Volume()
    if v>.0002:print('CONTACT SIDE',h,n,k,v)
 print('pad',client.in_collision_single(mesh(shoe()),return_names=True))
