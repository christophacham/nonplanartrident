from station import *
from clips import harness,tucked
project=folder.parent/'outputs/R2 250/Crossbow C' if folder.name=='.work-pivotC' else folder.parent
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
 plate=box((5.35,2.65,89.15),(24.25,7.65,135.65),1.65,'|Y')
 plate=plate.cut(box((9.13,1.7,100.55),(21.97,8.4,124.07),.62,'|Y'))
 web=xz([(5.2,81),(14,79),(23,90.1),(23,96.00),(9.4,96.00),(5.2,98.25)],4.5,3.05)
 hub=rc(px,pz,6,4.65,15.5)
 foot=box((22.3,10.3,88.95),(27.8,25.5,91.65),.6)
 foot=foot.fuse(box((20.75,6.2,89.5),(27.8,13.4,95.75),.65))
 pad=box((22.35,25.41,89.2),(26.2,28.15,96.6),.45)
 solid=spine.fuse(web,plate,hub,foot,pad).clean()
 solid=solid.cut(cyl((5,0,84.9),X,3.35,24))
 for z in (98.4,126.2):
  solid=solid.fuse(cham(rc(shaftX,z,7.58,1.10,1.62),.20,'>Y'))
 for z,z0,z1 in [(93.15,89.15,95.77),(131.45,128.85,135.5)]:
  solid=solid.fuse(box((11.35,7.48,z0),(19.75,9.97,z1),.48,'|Y'))
  solid=drill(solid,shaftX,z,5.51 if pilot else 5.969,10.4,2.2 if pilot else 2.501)
  solid=drill(solid,shaftX,z,1.5,9.9,1.685)
 solid=drill(solid,px,pz,16.92 if pilot else 17.499,22,2.2 if pilot else 2.501)
 return drill(solid,px,pz,14.2,19,1.70).clean()
@lru_cache(None)
def fixtures():
 g=[('Post and integral stop',body(),graph),('MG90S envelope',place(motor(),2),black)]+fixed()[2:4]+hardware()[:2]
 for i,z in enumerate([93.15,131.45]):
  g.extend([('M3 x 6 ear screw '+str(i+1),screw((shaftX,10.83,z),Y,1.49,6,2.85,1.65,1.155),steel),
            ('M3 ear washer '+str(i+1),tube((shaftX,10.03,z),Y,4.50,1.60,.8),gray),
            ('M3 insert servo '+str(i+1),insert(shaftX,5.97,z,False),brass)])
 for n,o,c in fixed()[6:8]:g.append((n,place(o,2),c))
 g+=[('M3 pivot insert',insert(px,17.5,pz,False),brass),
    ('M3 shoulder pivot D4 L4',shoulder_y(px,pz,21.50,4.,4.,3,6.,3.,2.),steel)]
 return g
@lru_cache(None)
def arm_pair():
 a,pin=Cfix()
 g=a[1].fuse(rc(px,pz,21.5,4.05,.80)).clean()
 g=drill(g,px,pz,21,27,2.055).clean()
 return [('C slotted rocker',g,'546CB4'),('Contact pin 3 x 18',pin[1],steel)]
@lru_cache(None)
def drive_pair():
 z=motorH[2];y=K[2]+5.5
 g=cross(shaftX,z,y,2.15,shaftX+R,z,3.60,2.60).fuse(rc(shaftX,z,y-.36,3.60,2.51)).clean()
 g=g.fuse(rc(shaftX+R,z,16.55,2.60,4)).clean()
 g=drill(drill(g,shaftX,z,y-1,y+3,1.12),shaftX,z,y-.70,y+1.5,2.415)
 g=drill(g,shaftX+R,z,16.,21.,1.01)
 return [('C drive link',g,red),('M2 slot follower D3 L5',shoulder_y(shaftX+R,z,20.55,3.,5.,2,5.,2,1.5),steel)]
def poseC(h):
 return fixtures()+[(n,turn(g,px,pz,angPin(px,pz,h)),c)for n,g,c in arm_pair()]+[(n,turn(g,shaftX,107,phi(h)),c)for n,g,c in drive_pair()]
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
