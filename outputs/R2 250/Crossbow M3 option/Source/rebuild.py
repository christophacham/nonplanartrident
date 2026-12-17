"""Rebuild the axial M3 option in a separate folder. Dimensions in mm."""
from pathlib import Path
from functools import lru_cache
from math import *
import numpy as np, cadquery as cq, trimesh as tm, csv, json
here=Path(__file__).resolve().parent
out=here/'Rebuilt'
out.mkdir(exist_ok=True)
delta=np.array([60.5,30.95,0])
def ref(k):return cq.Shape.importBrep(str(here/'pieces'/(k+'.brep')))
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
offset=np.array([-380.,0,-204.809])
red,graph,black,gray,steel,brass,white,blue='D9272F','333D49','1F272E','505E6C','A6B3BD','C99B4C','D8DFE5','334E6F'
def box(a,b,r=0,ax='|Z'):
 w=cq.Workplane().box(*np.subtract(b,a),centered=False)
 if r:w=w.edges(ax).fillet(r)
 return w.val().translate(a)
def cyl(p,d,r,l):return cq.Solid.makeCylinder(r,l,cq.Vector(*p),cq.Vector(*d))
def tube(p,d,r,i,l):return cyl(p,d,r,l).cut(cyl(p,d,i,l))
def fil(g,r,s):return cq.Workplane(obj=g).edges(s).fillet(r).val()
def cham(g,r,s):return cq.Workplane(obj=g).edges(s).chamfer(r).val()
def prism(v,delta):return cq.Solid.extrudeLinear(cq.Wire.makePolygon(v,close=True),[],delta)
def xz(v,y,h):return prism([(a,y,b) for a,b in v],(0,h,0))
def xy(v,z,h):return prism([(a,b,z) for a,b in v],(0,0,h))
def mesh(g,tol=.035):
 v,f=g.tessellate(tol,.14);return tm.Trimesh(np.array([p.toTuple()for p in v]),np.array(f))
def bounds(g):
 b=g.BoundingBox()
 return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],4)
def screw(p,d,r,length,head,h,hexr):
 u=np.array(p);v=np.array(d)
 cp=u-v*length
 a=cyl(tuple(cp),d,r,length+.06).fuse(fil(cyl(p,d,head,h),h*.42,'>X' if d==X else '<Y' if d==(0,-1,0) else '>Y'))
 pts=[(hexr*cos(pi*j/3),hexr*sin(pi*j/3))for j in range(6)]
 key=prism([(x,y,h*.47)for x,y in pts],(0,0,h))
 if d==X:key=key.rotate((0,0,0),Y,90)
 if d==Y:key=key.rotate((0,0,0),X,-90)
 if d==(0,-1,0):key=key.rotate((0,0,0),X,90)
 return a.cut(key.translate(p))
def nut(h):
 # 6 mm slot, the bearing lip is 2 mm below the frame face. Simplified roll-in profile.
 p=[(-2,-4.88),(-2.78,-4.88),(-5.6,-2.06),(-5.6,2.06),(-2.78,4.88),(-2,4.88)]
 z=xy(p,h-5.1,10.2)
 return cham(z,.24,'not |Z').cut(cyl((-6,0,h),X,1.51,5))
def insert(x,y,z,vertical):
 q=tube((0,0,0),Z,2.50,1.51,4)
 for a,h in [(0,.28),(1.73,.54),(3.72,.28)]:
  q=q.cut(tube((0,0,a-.001),Z,2.7,2.15,h+.002))
 if not vertical:q=q.rotate((0,0,0),X,-90)
 return q.translate((x,y,z))
def rc(x,z,y,r,t):
 return cyl((x,y,z),Y,r,t)
def cross(x,z,y,d,xx,zz,r=3.0,r2=None):
 r2=r if r2==None else r2
 h=np.hypot(xx-x,zz-z)
 u=-(zz-z)/h;v=(xx-x)/h
 a=xz([(x+u*r,z+v*r),(xx+u*r2,zz+v*r2),(xx-u*r2,zz-v*r2),(x-u*r,z-v*r)],y,d)
 return a.fuse(rc(x,z,y,r,d),rc(xx,zz,y,r2,d)).clean()
def drill(g,x,z,y0,y1,r):return g.cut(rc(x,z,y0,r,y1-y0))
def guide(x,y,z,l):return fil(cyl((x,y,z),Z,1.5,l),.27,'<Z')
def curve(w,p,q,r):
 return w.bezier([p,q,r],includeCurrent=True)
def cutEdge(g,r,cond,bevel=False):
 ed=[e for e in g.Edges() if cond(e)]
 return (g.chamfer(r,r,ed) if bevel else g.fillet(r,ed)) if ed else g
def bevelY(g,y,r=.34):
 return cutEdge(g,r,lambda e: abs(e.BoundingBox().ymin-y)<.0001 and abs(e.BoundingBox().ymax-y)<.0001,True)
gph='364453';iron='667685';jet='242F3A';crim='D02533'; honey='E39C33'; cyan='008D94';bright='D3DDE4'
shift=np.array([1.,0,1.])
def slide(h):return shift*float(h)
def capsule2(x,z,a,b,y,width,r):return cross(x,z,y,width,a,b,r)
def blank(coords,y,d,r=0):
 g=xz(coords,y,d)
 if r:g=fil(g,r,'|Y')
 return g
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
def postref():
 # 20x20 section measured from the printer, 6 mm slots
 p=[(-9,-10),(-3,-10),(-3,-8),(-6,-8),(-6,-7.06),(-2.94,-4),(-.52,-4),(0,-3.7),(.52,-4),(2.94,-4),(6,-7.06),(6,-8),(3,-8),(3,-10),(9,-10)]
 pts=[]
 for j in range(4):
  for x,y in p:
   for _ in range(j):x,y=-y,x
   pts.append((x-10,y))
 g=xy(pts,59.5,105.31)
 return g.cut(cyl((-10,0,58),Z,2.1,109))

name39='39C Crossbow - M3 screw alternative'
parts=out/'Parts';parts.mkdir(exist_ok=True)
@lru_cache(None)
def cap():
 g=ref('35').translate(tuple(delta))
 return g.Solids()[0]
def orient(g,p,ax,angle):
 print('print',p,g.isValid(),len(g.Solids()),bounds(g),flush=True)
 assert len(g.Solids())==1 and g.isValid()
 g.exportStep(str(parts/(p+'.step')))
 if angle:g=g.rotate((0,0,0),ax,angle)
 g=g.translate(tuple(-bounds(g)[:3]))
 path=parts/(p+'.stl')
 g.exportStl(str(path),tolerance=.009,angularTolerance=.087,relative=False)
 m=tm.load_mesh(path)
 if not m.is_volume:
  m.update_faces(m.nondegenerate_faces());m.update_faces(m.unique_faces());m.remove_unreferenced_vertices()
  assert m.is_volume
  m.export(path);m=tm.load_mesh(path)
 print('solid',len(m.split()),m.is_volume,len(m.faces),m.extents,m.volume)
 assert m.is_volume and len(m.split())==1
def fit():
 # Keep the horizontal test bores in the same print orientation as the slide.
 a=box((0,0,0),(45,10,7.55),1.8,'|Z')
 for j,d in enumerate([4.30,4.40,4.50]):
  x=7.5+15*j
  a=a.cut(cyl((x,6.5,-.1),Z,guide_dia/2,4),cyl((x,6.5,3.02),Z,d/2,5))
  for i in range(j+1):
   a=a.cut(cyl((x+(i-j/2)*1.8,1.55,6.62),Z,.53,2))
 return a.clean()
def trackFit():
 a=box((0,0,0),(27,13,5.5),2.)
 slot=cq.Workplane('XY').moveTo(13.5,6.5).slot2D(21.5,5.5).extrude(7).val()
 return a.cut(slot).clean()
if __name__=='__main__':
 orient(post(True),'01 Frame guide',Y,-90)
 orient(carriage(True),'02 M3 slide',X,90)
 orient(guideBush(),'03 Flanged guide bush x2',X,90)
 orient(spool(),'04 Spring collar x4',X,90)
 orient(fit(),'05 M3 seat test strip',X,90)
 orient(trackFit(),'06 Slot gauge',Z,0)
L0=np.linalg.norm(r1-r0)
def springpieces(h):
 # Neutral shape illustration with seats and coils. Eye and wire dimensions nominal.
 length=L0-h*sqrt(2.)
 u=(r1-r0)/L0
 lengthC=length-8.2
 path=cq.Wire.makeHelix(lengthC/27.,lengthC,2.3)
 body=cq.Solid.sweep(cq.Wire.makeCircle(.2,path.startPoint(),path.tangentAt(0)),[],path,True,True).translate((0,0,4.1))
 p=cq.Workplane('XZ').moveTo(-1.84,1.38).threePointArc((-2.3,0),(0,-2.3)).threePointArc((1.626346,-1.626346),(2.3,0)).lineTo(2.3,3.8).wire().val()
 eye=cq.Solid.sweep(cq.Wire.makeCircle(.2,p.startPoint(),p.tangentAt(0)),[],p,True,True)
 eye=eye.translate((0,0,.10))
 top=eye.mirror('XY',(0,0,length/2))
 def rot(s):return s.rotate((0,0,0),Y,45).translate(tuple(r0+slide(h)))
 return [(0,'Stationary eye',rot(top),steel),(1,'Slider eye',rot(eye),steel),(2,'ESS 3688 spring envelope',rot(body),'869AB0')]
def fixedColor(n,c):return {'contact screw':'1BAA9E','shuttle':'C92032','station':'303B48'}.get(n,c)
display={'station':'Post bracket and seat','shuttle':'Printed M3 slide - top entry','contact screw':'M3 x 20 SHCS contact screw','moving stud':'M3 x 12 lower spring','M3 nose insert':'M3x5x4 nose insert','spring stud':'M3 x 12 upper spring'}
def layout(h=0,x=0,y=0,i=0):
 f,m,tr=bodies()
 allitems=[(0,'2020 frame reference',postref(),'4B5664')]
 for group,l in enumerate((f,m)):
  for n,s,c in l:allitems.append((group,display.get(n,n),s.translate(tuple(slide(h)))if group else s,fixedColor(n,c)))
 allitems+=springpieces(h)
 lv=ref('50');pt=tuple(np.array([-9.986,-23.106,0.])+delta)
 lv=lv.rotate(pt,tuple(np.array(pt)+Z),i)
 for group,n,s,c in [(3,'Original upper plate',cap(),'536579'),(4,'Original lever',lv,red),(3,'Lever pivot',ref('49'),steel),(3,'Pivot block section',ref('44').cut(ref('49')).clean(),graph),(5,'Original left duct section',cq.Shape.importBrep(str(here/'pieces'/'sideR.brep')),'475769'),(5,'Original crown section',cq.Shape.importBrep(str(here/'pieces'/'crown.brep')),'64778A')]:
  allitems.append((group,n,s.translate((x,y,0)),c))
 return allitems
def orient39(s):return s.translate((-30,-18,-111)).rotate((0,0,0),Z,180.)
def build():
 f=out/(name39+'.step')
 a=cq.Assembly(name=name39)
 names=[];groups=[]
 for j,(t,n,s,c) in enumerate(layout()):
  g=orient39(s)
  print(j,t,n,g.isValid(),len(g.Solids()),flush=True)
  assert g.isValid()and len(g.Solids())==1
  a.add(g.Solids()[0],name=f'{j+1:02d} '+n,color=cq.Color(*[k/255 for k in bytes.fromhex(c)]))
  names.append([j+1,n,t]);b=bounds(g)
  groups.append([t,*np.round((b[3:]+b[:3])/2,4).tolist()])
 a.export(str(f),write_pcurves=True)
 with open(out/'dims.json','w') as ff:json.dump(groups,ff)
 print('Body groups',groups)
 gs=cq.importers.importStep(str(f)).val().Solids()
 print('reimported',f.stat().st_size,len(gs),[j for j,g in enumerate(gs) if not g.isValid()])
 assert len(gs)==len(names) and all(g.isValid()for g in gs)
if __name__=='__main__':build()

# 39E only, parked at the actual assembly origin.
def mounted_step():
 objs=layout(11)
 a=cq.Assembly(name='39E Crossbow - installed M3 dock')
 total=0
 for i,(t,n,g,c) in enumerate(objs):
  if i==0 or t>2:continue
  b=orient39(g).rotate((0,0,0),Z,180).translate((-350,18,-93.809))
  assert np.allclose(bounds(b),bounds(g.translate(tuple(offset))),atol=.0002)
  assert len(b.Solids())==1 and b.isValid(),n
  total+=1
  print(i,n,bounds(b),flush=True)
  a.add(b.Solids()[0],name=f'{i+1:02d} '+n,color=cq.Color(*[k/255 for k in bytes.fromhex(c)]))
 f=out/'39E Crossbow - installed M3 dock.step'
 a.export(str(f),write_pcurves=True)
 q=cq.importers.importStep(str(f)).val().Solids()
 assert len(q)==total==25 and all(s.isValid()for s in q)
 print('reimport OK',len(q))
if __name__=='__main__':mounted_step()
