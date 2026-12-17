from station import *
from clips import harness,tucked
project=folder.parent/'outputs/R2 250/Crossbow C unified' if folder.name=='.work-Cfinish' else folder.parent
mount_name='36 Crossbow - MG90S retractable dock'
wire_name='37 Internal servo lead and 2020 clips'
# Keep the V17 pin path. Support the smooth pivot on an insert, keep the two post holes and locate both MG90S ears.
def shoulder_y(x,z,y,dia,shoulder,thread,hd,hh,across):
 s=cyl((x,y-4,z),Y,thread/2-.01,4.05)
 s=s.fuse(cyl((x,y,z),Y,dia/2,shoulder+.04))
 collar=cham(cyl((x,y+shoulder,z),Y,hd/2,hh),.12,'>Y')
 return s.fuse(collar).clean().cut(xz([(x+across/sqrt(3)*cos(j*pi/3),z+across/sqrt(3)*sin(j*pi/3)) for j in range(6)],y+shoulder+hh*.52,hh))
def curve(w,p,q,r):
 return w.bezier([p,q,r],includeCurrent=True)
def cutEdge(g,r,cond,bevel=False):
 ed=[e for e in g.Edges() if cond(e)]
 return (g.chamfer(r,r,ed) if bevel else g.fillet(r,ed)) if ed else g
def bevelY(g,y,r=.34):
 return cutEdge(g,r,lambda e: abs(e.BoundingBox().ymin-y)<.0001 and abs(e.BoundingBox().ymax-y)<.0001,True)
def websection(y,L):
 # A continuous lower edge sweeps off the pivot and out below the flat working seat.
 w=cq.Workplane('XZ',origin=(0,y,0)).moveTo(6.2,84)
 w=w.threePointArc((11,79.2),(14.84,81.12)).lineTo(19.4,87.2)
 w=curve(w,(20.3,88.4),(21.16,89.02),(22.95,89.02)).lineTo(27.80,89.02).lineTo(27.8,91.65).lineTo(21.78,91.65)
 w=curve(w,(18.6,91.65),(17.45,88.37),(14.0,88.37))
 w=curve(w,(12.85,88.37),(12.38,88.8),(11.,88.8))
 return w.threePointArc((7.60588745,87.39411255),(6.2,84)).close().extrude(L).val()
def lower():
 # Plan view of the same rib. The end wraps up alongside the stop, outside the swept link.
 w=cq.Workplane('XY',origin=(0,0,74)).moveTo(4,1.68).lineTo(21.5,1.68)
 w=curve(w,(25.1,1.68),(27.8,6.2),(27.8,9.9)).lineTo(27.8,25.0)
 w=w.threePointArc((26.87738636,27.22738636),(24.65,28.15)).lineTo(24.1,28.15)
 w=w.threePointArc((22.54436508,27.50563492),(21.9,25.95)).lineTo(21.9,22.55)
 w=curve(w,(21.9,21.78),(21.35,21.5),(20.6,21.5)).lineTo(4,21.5).close()
 # Wrap the stop around the end of the lower web with a shared outside radius.
 s=cq.Workplane('XZ',origin=(0,28.8,0)).moveTo(21.9,89.5).lineTo(27.8,89.5).lineTo(27.8,91.55)
 s=s.threePointArc((24.85,94.50),(21.9,91.55)).close().extrude(3.34).val()
 g=websection(28.8,27.12).fuse(s).clean()
 return g.intersect(w.extrude(29).val()).clean()
def framepad():
 # One curved flank from the upright into the front pad. Keep both reliefs for the post driver.
 w=cq.Workplane('XZ',origin=(0,6.80,0)).moveTo(5.65,86.15).lineTo(11,86.15)
 w=curve(w,(16,86.15),(24.25,86.85),(24.25,95.25)).lineTo(24.25,129.25)
 w=curve(w,(24.25,133.8),(21.83,136.35),(17.25,136.35)).lineTo(13.7,136.35)
 w=curve(w,(10.55,136.35),(8.7,138.1),(7.35,140.8)).lineTo(5.65,140.8)
 g=w.close().extrude(5.12).val()
 
 return g
@lru_cache(None)
def body(pilot=False):
 spine=cham(box((0,-9.35,78.8),(7.35,9.35,153),3.85,'|X'),.58,'>X')
 plate=framepad()
 g=spine.fuse(plate,lower()).clean()
 for h in (84.9,146.4):
  g=g.cut(cyl((-1,0,h),X,1.73,12),cyl((5,0,h),X,3.35,24))
 g=g.cut(box((9.13,.7,100.55),(21.97,10,124.07),.75,'|Y'))
 for z in (98.4,126.2):
  g=g.fuse(cham(rc(shaftX,z,6.72,1.10,1.62),.2,'>Y'))
 for z,z0,z1 in [(93.15,89.15,95.77),(131.45,128.85,135.5)]:
  pad=box((11.35,6.55,z0),(19.75,9.12,z1),1.85,'|Y')
  pad=bevelY(pad,9.12,.3)
  g=g.fuse(pad).clean()
  g=g.cut(cyl((shaftX,9.17,z),Y,4.64,14))
  g=drill(g,shaftX,z,1.1,6.23 if pilot else 5.681,2.2 if pilot else 2.501)
  g=drill(g,shaftX,z,1.5,10.1,1.685)
 g=drill(g,px,pz,16.92 if pilot else 17.499,22,2.2 if pilot else 2.501)
 return drill(g,px,pz,14.2,19,1.70).clean()

@lru_cache(None)
def fixtures():
 g=[('Post and integral stop',body(),'2D3742'),('MG90S envelope',place(motor(),2).translate((0,-.85,0)),black)]+fixed()[2:4]+hardware()[:2]
 for i,z in enumerate([93.15,131.45]):
  g.extend([('M3 x 8 ear screw '+str(i+1),screw((shaftX,9.98,z),Y,1.49,8,2.85,1.65,1.155),steel),
            ('M3 ear washer '+str(i+1),tube((shaftX,9.18,z),Y,4.50,1.60,.8),gray),
            ('M3 insert servo '+str(i+1),insert(shaftX,1.68,z,False),brass)])
 g.append(('Factory spline envelope',tube((shaftX,16.6,107),Y,2.38,.94,2.19),brass))
 g.append(('Horn retaining screw - confirm',screw((shaftX,20.55,107),Y,.90,3.95,2.,1.10,.77),steel))
 g+=[('M3 pivot insert',insert(px,17.5,pz,False),brass),
    ('M3 shoulder pivot D4 L4',shoulder_y(px,pz,21.50,4.,4.,3,6.,3.,2.),gray)]
 return g
# Relative to the station origin. Horn dimensions are fit assumptions from a single-arm micro servo.
pinCX,pinCY=33.56,27.45
def rockerAngle(h):
 a=pinCX-px
 r=np.hypot(a,1.4)
 return degrees(asin((h-1.4)/r)+asin(1.4/r))
def driverAngle(h):
 a=radians(beta0+rockerAngle(h))
 return degrees(a+asin((rx*sin(a)-rz*cos(a))/R))
def inst2(x,y,z):
 g=tube((x,y,z),Y,1.80,1.01,3.)
 for y0 in [0,1.32,2.75]:
  g=g.cut(tube((x,y+y0-.001,z),Y,1.88,1.57,.26))
 return g
def hexKey(x,y,z):
 return xz([(x+.53*cos(j*pi/3),z+.53*sin(j*pi/3))for j in range(6)],y,1.05)
def sweptFace(y0,l):
 a=radians(beta0);u=cos(a);v=sin(a)
 # Tangent sides joining the pivot eye and the slot, sized for the full motion.
 def path(s,t):return (px+s*u-v*t,pz+s*v+u*t)
 w=cq.Workplane('XZ',origin=(0,y0+l,0)).moveTo(*path(0,4.05))
 w=curve(w,path(10.2,4.05),path(32,3.62),path(42,3.62))
 w=w.threePointArc(path(45.62,0),path(42,-3.62))
 w=w.lineTo(*path(29.1,-3.62))
 q=path(29.1,-3.62)
 r=(q[1]-101.8)/(1+u)
 cx=q[0]+v*r
 w=w.threePointArc((cx-r,101.8+r),(cx,101.8))
 w=w.lineTo(33.85,101.8).threePointArc((36.32487,100.77487),(37.35,98.3)).lineTo(37.35,98.15)
 w=w.threePointArc((36.32487,95.67513),(33.85,94.65)).lineTo(33.65,94.65)
 w=curve(w,(30.46,94.65),(29.80,91.65),(27.40,91.65)).lineTo(21.53,91.65)
 w=curve(w,(20.76,91.65),path(6.2,-4.05),path(0,-4.05))
 w=w.threePointArc(path(-4.05,0),path(0,4.05))
 return w.close().extrude(l).val()
@lru_cache(None)
def rock(pilot=False):
 a=radians(beta0);u,v=cos(a),sin(a);y=22.05
 # Single extruded contour across the pin and drive. The pin boss grows only on the reverse side.
 g=sweptFace(y,8.07)
 g=g.cut(xz([(-10,70),(29.3,70),(29.3,97.54),(48,116.24),(48,140),(-10,140)],25.36,7)).clean()
 # Round pin tower back edges and relieve at the root.
 g=cutEdge(g,1.35,lambda e:e.geomType()=='LINE' and abs(e.Center().x-29.30)<.005 and abs(e.Center().y-30.12)<.005 and e.Length()>3.1)
 g=cutEdge(g,1.15,lambda e:e.geomType()=='LINE' and abs(e.Center().x-29.30)<.005 and abs(e.Center().y-25.36)<.005 and e.Length()>3.1)
 g=bevelY(g,30.12,.33)
 g=bevelY(g,22.05,.24)
 g=g.fuse(rc(px,pz,21.5,3.65,.80)).clean()
 slot=cross(px+33.75*u,pz+33.75*v,y-.5,4.5,px+41.25*u,pz+41.25*v,1.65)
 g=drill(g.cut(slot),px,pz,21,27,2.055)
 g=g.cut(cyl((pinCX,pinCY,93.9),Z,1.53,8.4))
 g=drill(g,pinCX,98.23,20.5,25.46 if pilot else 25.051,1.60 if pilot else 1.801)
 return drill(g,pinCX,98.23,20.50,27.38,1.12).clean()

@lru_cache(None)
def arm_pair():
 screw0=cham(cyl((pinCX,21.95,98.23),Y,.99,4),.1,'not |Y').cut(hexKey(pinCX,21.94,98.23))
 return [('Printed C rocker',rock(),'CB202B'),('Contact pin 3 x 18',guide(pinCX,pinCY,82.6,18),steel),('M2 insert pin clamp',inst2(pinCX,22.05,98.23),brass),('M2 x 4 flat point',screw0,gray)]
HO=-36
def hornform(gap=0):
 # 7 mm hub and a tapered arm, 17 mm shaft-to-tip, 1.5 mm face thickness.
 x=shaftX;y=107
 a=rc(x,y,16.76-gap,3.5+gap,2.79+gap)
 a=a.fuse(cross(x,y,18.05-gap,1.50+gap,x+14.95,y,2.85+gap,2.05+gap)).clean()
 return turn(a,x,y,HO)
def realhorn():
 a=drill(hornform(),shaftX,107,16.5,18.82,2.40)
 a=drill(a,shaftX,107,16.65,19.7,1.07)
 for d in (6.9,9.5,12.1,14.7):
  a=drill(a,shaftX+d*cos(radians(HO)),107+d*sin(radians(HO)),17,20,.55)
 return a
@lru_cache(None)
def adapter(pilot=False,gap=.20):
 x=shaftX;z=107.;r=shaftX+R
 # Rounded triangular adapter, following the horn and the follower centerlines.
 w=cq.Workplane('XZ',origin=(0,20.55,0)).moveTo(15.55,112.25)
 w=curve(w,(20,112.25),(29.8,110.78),(33.05,110.78))
 w=w.threePointArc((36.8,107.3),(36.2,104.87))
 w=curve(w,(34.4,102.14),(32.7,99.24),(30.96,96.55))
 w=w.threePointArc((28.08,94.54),(25.33,95.13))
 w=curve(w,(22.00,97.17),(16.05,100.37),(12.29,102.9))
 w=w.threePointArc((10.31,107.25),(15.55,112.25))
 g=w.close().extrude(3.66).val()
 g=bevelY(g,20.55,.26)
 g=bevelY(g,16.89,.3)
 g=g.fuse(rc(r,z,15.55,3.56,4.35)).clean()
 g=g.cut(hornform(gap).fuse(turn(cross(x,z,15.9,2.70,x+14.95,z,2.85+gap,2.05+gap),x,z,HO)).clean())
 g=drill(g,x,z,16.60,22,1.15)

 g=drill(g,r,z,17.06 if pilot else 17.549,21.8,1.60 if pilot else 1.801)
 g=drill(g,r,z,15.,21.,1.12)
 return g.clean()

@lru_cache(None)
def drive_pair():
 return [('Horn adapter',adapter(),'414D5C'),('M2 shoulder follower',shoulder_y(shaftX+R,107,20.55,3.,5.,2,5.,2,1.5),gray),('Stock single-arm horn - nominal',realhorn(),black),('M2 insert follower',inst2(shaftX+R,17.55,107),brass)]
def poseC(h):
 return fixtures()+[(n,turn(g,px,pz,rockerAngle(h)),c)for n,g,c in arm_pair()]+[(n,turn(g,shaftX,107,driverAngle(h)),c)for n,g,c in drive_pair()]
def self_test(v,h):
 for i,(n,g,c)in enumerate(v):
  if not g.isValid() or len(g.Solids())!=1:print('ERROR',n,g.isValid(),len(g.Solids()))
  a=bounds(g)
  for j,(m,k,col)in enumerate(v[:i]):
   if h and i<len(fixtures()):continue
   b=bounds(k)
   if min(a[3:]-b[:3])<.00001 or min(b[3:]-a[:3])<.00001:continue
   q=g.intersect(k)
   if abs(q.Volume())>.0001:print('HIT',h,i,j,n,m,q.Volume(),bounds(q))
 print('tested',h,len(v),flush=True)
if __name__=='__main__':
 w,L=tucked();print('lead',L)
 for h in [0,13,3.25,6.5,9.75]:
  self_test(poseC(h)+[('lead',w.translate(tuple(-offset)),steel)],h)
 print('pilot',body(True).isValid(),len(body(True).Solids()))
