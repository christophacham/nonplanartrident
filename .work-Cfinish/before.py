from station import *
from clips import harness,tucked
project=folder.parent/'outputs/R2 250/Printed Crossbow C' if folder.name=='.work-printedC' else folder.parent
mount_name='36 Crossbow - MG90S retractable dock'
wire_name='37 Internal servo lead and 2020 clips'
# Same pin path as station C. Support the smooth pivot on an insert, keep the two post holes and locate both MG90S ears.
def shoulder_y(x,z,y,dia,shoulder,thread,hd,hh,across):
 s=cyl((x,y-4,z),Y,thread/2-.01,4.05)
 s=s.fuse(cyl((x,y,z),Y,dia/2,shoulder+.04))
 collar=cham(cyl((x,y+shoulder,z),Y,hd/2,hh),.12,'>Y')
 return s.fuse(collar).clean().cut(xz([(x+across/sqrt(3)*cos(j*pi/3),z+across/sqrt(3)*sin(j*pi/3)) for j in range(6)],y+shoulder+hh*.52,hh))
@lru_cache(None)
def body(pilot=False):
 spine=cham(box((0,-9.35,78.8),(7.35,9.35,153),3,'|X'),.5,'>X')
 for h in (84.9,146.4):
  spine=spine.cut(cyl((-1,0,h),X,1.73,12),cyl((5,0,h),X,3.35,6))
 plate=box((5.35,1.68,88.88),(24.25,6.80,135.85),1.65,'|Y')
 plate=plate.cut(box((9.13,0.7,100.55),(21.97,8.4,124.07),.62,'|Y'))
 web=xz([(5.2,81),(14,79),(23,90.1),(23,96.00),(9.4,96.00),(5.2,98.25)],3.6,3.1)
 hub=rc(px,pz,6,4.65,15.5)
 foot=box((22.3,10.3,88.95),(27.8,25.5,91.65),.6)
 foot=foot.fuse(box((20.75,6.2,89.5),(27.8,13.4,95.75),.65))
 pad=box((22.35,25.41,89.2),(26.2,28.15,96.6),.45)
 solid=spine.fuse(web,plate,hub,foot,pad).clean()
 solid=solid.cut(cyl((5,0,84.9),X,3.35,24))
 for z in (98.4,126.2):
  solid=solid.fuse(cham(rc(shaftX,z,6.72,1.10,1.62),.20,'>Y'))
 for z,z0,z1 in [(93.15,89.15,95.77),(131.45,128.85,135.5)]:
  solid=solid.fuse(box((11.35,6.62,z0),(19.75,9.12,z1),.48,'|Y'))
  solid=drill(solid,shaftX,z,1.1,6.23 if pilot else 5.681,2.2 if pilot else 2.501)
  solid=drill(solid,shaftX,z,1.5,9.9,1.685)
 solid=drill(solid,px,pz,16.92 if pilot else 17.499,22,2.2 if pilot else 2.501)
 return drill(solid,px,pz,14.2,19,1.70).clean()
@lru_cache(None)
def fixtures():
 g=[('Post and integral stop',body(),graph),('MG90S envelope',place(motor(),2).translate((0,-.85,0)),black)]+fixed()[2:4]+hardware()[:2]
 for i,z in enumerate([93.15,131.45]):
  g.extend([('M3 x 8 ear screw '+str(i+1),screw((shaftX,9.98,z),Y,1.49,8,2.85,1.65,1.155),steel),
            ('M3 ear washer '+str(i+1),tube((shaftX,9.18,z),Y,4.50,1.60,.8),gray),
            ('M3 insert servo '+str(i+1),insert(shaftX,1.68,z,False),brass)])
 g.append(('Factory spline envelope',tube((shaftX,16.6,107),Y,2.38,.94,2.19),brass))
 g.append(('Horn retaining screw - confirm',screw((shaftX,20.55,107),Y,.90,3.95,2.,1.10,.77),steel))
 g+=[('M3 pivot insert',insert(px,17.5,pz,False),brass),
    ('M3 shoulder pivot D4 L4',shoulder_y(px,pz,21.50,4.,4.,3,6.,3.,2.),steel)]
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
@lru_cache(None)
def rock(pilot=False):
 # Recut from the unbored rocker, preserving the stop, follower track and pivot.
 a=radians(beta0);u,v=cos(a),sin(a);y=22.05
 g=xz([(px-2.5,pz+1),(px+1,pz-2.9),(21.4,91.65),(27.4,91.65),(33.9,95.2),(33.8,100.4),(26.5,100.4),(17,93.5)],y,3.31)
 boss=box((29.3,22.05,94.65),(37.35,30.12,101.80))
 boss=fil(boss,1.65,"|Z and >Y")
 boss=fil(boss,.48,"|Z and <Y")
 boss=cham(boss,.26,"not |Z")
 g=g.fuse(rc(px,pz,21.5,4.05,3.86),boss,cross(px,pz,y,3.31,px+42*u,pz+42*v,3.6,3.55)).clean()
 slot=cross(px+33.75*u,pz+33.75*v,y-.5,4.5,px+41.25*u,pz+41.25*v,1.65)
 g=drill(g.cut(slot),px,pz,21,27,2.055)
 g=g.cut(cyl((pinCX,pinCY,93.9),Z,1.53,8.4))
 g=drill(g,pinCX,98.23,20.5,25.46 if pilot else 25.051,1.60 if pilot else 1.801)
 return drill(g,pinCX,98.23,20.50,27.38,1.12).clean()
@lru_cache(None)
def arm_pair():
 screw0=cham(cyl((pinCX,21.95,98.23),Y,.99,4),.1,'not |Y').cut(hexKey(pinCX,21.94,98.23))
 return [('Printed C rocker',rock(),'546CB4'),('Contact pin 3 x 18',guide(pinCX,pinCY,82.6,18),steel),('M2 insert pin clamp',inst2(pinCX,22.05,98.23),brass),('M2 x 4 flat point',screw0,gray)]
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
 g=cross(x,z,16.89,4.26,r,z,5.25,3.66)
 a=turn(cross(x,z,16.89,4.26,x+14.95,z,5.25,3.68),x,z,HO)
 g=g.fuse(a,rc(r,z,15.55,3.67,5.0)).clean()
 g=g.cut(rc(r,z,20.55,4.0,1))
 g=g.cut(hornform(gap).fuse(turn(cross(x,z,15.9,2.70,x+14.95,z,2.85+gap,2.05+gap),x,z,HO)).clean())
 g=drill(g,x,z,16.60,22,1.15)
 g=drill(g,x,z,20.55,22,2.35)
 g=drill(g,r,z,17.06 if pilot else 17.549,21.8,1.60 if pilot else 1.801)
 g=drill(g,r,z,15.,21.,1.12)
 return g.clean()
@lru_cache(None)
def drive_pair():
 return [('Horn adapter',adapter(),red),('M2 shoulder follower',shoulder_y(shaftX+R,107,20.55,3.,5.,2,5.,2,1.5),steel),('Stock single-arm horn - nominal',realhorn(),black),('M2 insert follower',inst2(shaftX+R,17.55,107),brass)]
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
