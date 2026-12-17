"""MG90S frame module. All dimensions mm. X=0 is the inside face of the front-left post, Y=0 the front horizontal frame centre, Z=0 the head design datum."""
import cadquery as cq, numpy as np, trimesh as tm
from pathlib import Path
from math import pi,sqrt,sin,cos,radians,degrees,asin
from functools import lru_cache
folder=Path(__file__).resolve().parent
out=folder if folder.name!='.working-twin14' else folder.parent/'outputs/R2 250/Twin guide screw dock'
if folder.name=='Source':out=folder.parent
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
offset=np.array([-380.,0,-204.809])
red,graph,black,gray,steel,brass,white,blue='D9272F','333D49','1F272E','505E6C','A6B3BD','C99B4C','D8DFE5','334E6F'
name='36 Crossbow - MG90S retractable dock'
pinX,pinY=33.15,27.95
shaftX,shaftZ=15.55,118.10
rHorn=16.75
stroke=13.
guideX=32.
guideY=(3.6,16.80)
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
@lru_cache(None)
def chassis(pilot=False):
 # Front corner spine, ears and an open C guide, with top insertion for the rails.
 spine=box((0,-9.35,78.8),(7.35,9.35,153.0),3.0,'|X')
 spine=cham(spine,.58,'>X')
 rib=xz([(5.7,87.15),(11.2,90),(29.0,90),(29,94.8),(22.75,98.7),(9.7,98.7),(5.7,103.0)],-.50,10.)
 rib=fil(rib,1.,'|Y')
 flange=xz([(5.3,91),(21,91),(25.48,96),(25.48,139.6),(20.6,147.15),(11.4,147.15),(5.3,150.3)],5,5.8)
 flange=fil(flange,1.5,'|Y')
 post=box((22.7,-.5,90),(25.48,21,129.6),.7)
 bottom=cham(box((22.70,-.5,90.80),(36.25,21.,94.8),1.85),.32,'not |Z')
 top=cham(box((22.70,-.5,126.3),(36.25,21.,129.6),1.85),.32,'not |Z')
 # tie window in the upper web
 g=spine.fuse(rib,flange,post,bottom,top).clean()
 g=g.cut(box((9.02,-1,111.50),(22.08,13,135.30),.63,'|Y'))
 g=g.cut(box((10,1,95.8),(20.6,12,99.8),1.4,'|Y'))
 g=g.cut(box((21,-3,100.8),(26,0.5,119.8),.8,'|Z'))
 # A common 2 mm key for the frame, clamp and shoulder screws.
 for h in [84.9,146.4]:
  g=g.cut(cyl((-1,0,h),X,1.73,12),cyl((5.00,0,h),X,3.35,6))
 # Shoulder screws sit on the two lower heat-set inserts. Both heads have 0.2 mm axial relief.
 bore=2.2 if pilot else 2.501
 for yy in guideY:
  g=g.cut(cyl((guideX,yy,125),Z,2.125,9),cyl((guideX,yy,89.7),Z,bore,6.0))
 # Two integral pilots index the servo ears. Washers bridge the flange and ear instead of drilling the servo.
 for z in (109.5,137.3):
  g=g.fuse(cham(cyl((shaftX,3.45,z),Y,1.10,1.80),.23,'<Y'))
 for z in (104.25,142.55):
  # 2.9 mm edge distance to the servo ear. The pad is full-width around the insert and relieved at the ear.
  zz=(100.2,106.84) if z<120 else (139.96,146.60)
  pad=box((11.35,2.68,zz[0]),(19.75,5.55,zz[1]),.50,'|Y')
  g=g.fuse(pad)
  g=g.cut(cyl((shaftX,2.0,z),Y,bore,5.15 if pilot else 4.681),cyl((shaftX,2.0,z),Y,1.685,10))
 # Two tie slots at the cable end of the case.
 for h in (132.4,136.8):g=g.cut(box((-.5,3.7,h-.92),(8,7.65,h+.92),.75,'|X'))
 return g.clean()
@lru_cache(None)
def motor():
 # DATUM: overall 22.8 x 12.2 x 28.5. Mounting ears and output location are fit assumptions.
 case=cham(box((9.45,-1.90,112.0),(21.65,21.0,134.8),.96,'|Y'),.35,'not |Y')
 ears=box((9.45,2.62,107.15),(21.65,5,139.65),1.3,'|Y')
 case=case.fuse(ears).clean()
 for z in (109.50,137.30):
  case=case.cut(cyl((shaftX,2,z),Y,1.32,4))
 cap=cyl((shaftX,-4.8,shaftZ),Y,5.85,3.2).fuse(cyl((shaftX,-4.25,shaftZ+5.6),Y,2.75,2.65))
 return case.fuse(cap).clean()
@lru_cache(None)
def horn():
 # Custom follower arm rotates on the nominal servo spline.
 c=shaftX;f=c+rHorn;z=shaftZ
 lever=xz([(c,z-3.55),(f,z-2.45),(f,z+2.45),(c,z+3.55)],-7.65,2.15)
 lever=lever.fuse(cyl((c,-7.65,z),Y,3.60,2.51),cyl((f,-7.65,z),Y,2.49,2.15)).clean()
 lever=lever.cut(cyl((c,-9,z),Y,1.12,4.5),cyl((c,-7,z),Y,2.415,3),cyl((f,-8,z),Y,1.04,4))
 return lever
@lru_cache(None)
def slide():
 # Metal crosshead with two bushings and a blind pin seat on its underside.
 p=[(27.,-4.8),(36.87,-4.8),(37.55,-4.12),(37.55,26.55),(35.3,29.95),(30.65,29.95),(26.32,21.0),(26.32,-4.12)]
 g=xy(p,100.6,9)
 g=fil(g,.62,'|Z')
 g=cham(g,.28,'not |Z')
 for yy in guideY:g=g.cut(cyl((guideX,yy,99),Z,3.015,12))
 g=g.cut(cyl((pinX,pinY,99.9),Z,1.515,7.75))
 return g.clean()
def helix(z0,z1,yy):
 r=2.60;wire=.19;H=z1-z0-2*wire
 path=cq.Wire.makeHelix(H/8,H,r)
 profile=cq.Wire.makeCircle(wire,cq.Vector(r,0,0),cq.Vector(0,r,H/(16*pi)))
 g=cq.Solid.sweep(profile,[],path,True,True)
 return g.translate((guideX,yy,z0+wire))
def shoulder(y):
 # Accu SSH-M3-35-4-A4 smooth shoulder screw. Nominal threads represented as cylinders.
 h=94.8
 screw=cyl((guideX,y,h-4),Z,1.49,4.08).fuse(cyl((guideX,y,h),Z,2.0,35.04))
 head=cham(cyl((guideX,y,h+35),Z,3,3),.145,'>Z')
 key=xy([(guideX+1.1547*cos(j*pi/3),y+1.1547*sin(j*pi/3)) for j in range(6)],h+36.25,3)
 return screw.fuse(head).clean().cut(key)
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
@lru_cache(None)
def fixed():
 g=[('Upright mount - installed seats',chassis(),graph),('MG90S servo envelope',motor(),black)]
 for i,h in enumerate([84.9,146.4]):
  g.append((['Lower','Upper'][i]+' M3 x 10 post screw',screw((5.,0,h),X,1.49,10,2.85,1.65,1.155),steel))
 for i,z in enumerate([104.25,142.55]):
  g.append((['Lower','Upper'][i]+' M3 x 6 ear clamp',screw((shaftX,1.82,z),(0,-1,0),1.49,6,2.85,1.65,1.155),steel))
 g.append(('Output spline reference',tube((shaftX,-6.99,shaftZ),Y,2.38,.94,2.19),brass))
 g.append(('Horn screw',screw((shaftX,-7.65,shaftZ),(0,-1,0),.90,2.77,1.95,1.35,.77),gray))
 for i,y in enumerate(guideY):g.append(('M3 shoulder screw D4 x 35 '+str(i+1),shoulder(y),steel))
 return g
@lru_cache(None)
def hardware():
 g=[]
 for i,z in enumerate([84.9,146.4]):g.append(('M3 2020 T-nut '+str(i+1),nut(z),gray))
 for i,z in enumerate([104.25,142.55]):g.append(('M3 x 9 x 0.8 washer '+str(i+1),tube((shaftX,1.82,z),Y,4.5,1.60,.8),gray))
 for i,z in enumerate([104.25,142.55]):g.append(('M3 heat insert - servo '+str(i+1),insert(shaftX,2.68,z,False),brass))
 for i,y in enumerate(guideY):g.append(('M3 heat insert - guide '+str(i+1),insert(guideX,y,90.8,True),brass))
 return g
def deg(lift):return degrees(asin((lift-stroke/2)/rHorn))
@lru_cache(None)
def moving():
 x=shaftX+rHorn
 return [('Follower arm',horn(),red),('Follower axle',screw((x,-1.95,shaftZ),Y,1,5.6,1.73,1.04,.62),gray),
  ('Roller 4 x 3',tube((x,-5.25,shaftZ),Y,2,1.04,3.2),white),
  ('Guided crosshead',slide(),red),('Contact pin 3 x 25',fil(cyl((pinX,pinY,82.60),Z,1.50,25),.32,'<Z'),steel)]+[('Bush 4 x 6 x 8 '+str(j+1),tube((guideX,y,101.1),Z,3.0,2.04,8),brass) for j,y in enumerate(guideY)]
def pose(lift,springs=True):
 v=fixed().copy()
 for j,(n,g,c) in enumerate(moving()):
  g=g.rotate((shaftX,0,shaftZ),(shaftX,-1,shaftZ),deg(lift)) if j<3 else g.translate((0,0,lift))
  v.append((n,g,c))
 if springs:
  for i,y in enumerate(guideY):v.append(('Return spring '+str(i+1),helix(94.8,100.6+lift,y),gray))
 return v+hardware()
def test(lift):
 v=pose(lift)
 for i,(n,g,c) in enumerate(v):
  if not g.isValid() or len(g.Solids())!=1:print('ERROR',i,n,g.isValid(),len(g.Solids()))
  a=bounds(g)
  for j,(m,h,k) in enumerate(v[:i]):
   b=bounds(h)
   if min(a[3:]-b[:3])<1e-5 or min(b[3:]-a[:3])<1e-5:continue
   vol=g.intersect(h).Volume()
   if abs(vol)>.0001:print('HIT',lift,i,n,j,m,round(vol,4))
 print('checked',lift,len(v),flush=True)
if __name__=='__main__':
 for u in [13,0,6.5]:test(u)
