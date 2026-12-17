"""Cutter stations in the frame's front-left coordinate system, millimetres."""
from v14 import *
import v14 as original
from math import atan2,acos
out=folder.parent/'outputs/R2 250/Cutter comparison' if folder.name=='.study-crossbow' else folder.parent
names=['Single pin','Direct horn','Pivot stop','V14 twin']
codes='ABCD'
colors=['087e79','C75526','5067AB','B42639']
K=[15.4,16.4,12.65,0]
motorH=[141.1,85.5,107.,118.1]
flip=[-1,1,1,1]
PIV=(11.,84.)
def turn(g,ax,az,a):return g.rotate((ax,0,az),(ax,-1,az),float(a))
def place(g,i):
 if i==3:return g
 if i==0:return g.rotate((0,0,0),X,180).translate((0,K[i],shaftZ+motorH[i]))
 return g.mirror('XZ').translate((0,K[i],motorH[i]-shaftZ))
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
def helixpin(h):
 wire=.20;r=2.13;L=h-2*wire
 path=cq.Wire.makeHelix(L/9,L,r)
 return cq.Solid.sweep(cq.Wire.makeCircle(wire,cq.Vector(r,0,0),cq.Vector(0,r,L/(18*pi))),[],path,True,True).translate((pinX,pinY,119.5+wire))
def angPin(x,z,h=13):
 return degrees(asin((82.6+h-z)/np.hypot(pinX-x,82.6-z))-atan2(82.6-z,pinX-x))
def toRot(h):
 # Return crank and output angles from pin lift.
 return [deg(h),angPin(shaftX,motorH[1],h),angPin(*PIV,h),deg(h)]
px,pz=PIV
rx=shaftX-px;rz=motorH[2]-pz
R=17.5
start=15.
beta0=degrees(atan2(rz+R*sin(radians(start)),rx+R*cos(radians(start))))
def phi(h):
 a=radians(beta0+angPin(*PIV,h))
 return degrees(a+asin((rx*sin(a)-rz*cos(a))/R))
def irange(s,g):return (s[0]+g[0],s[1]+g[1])
def frame(i):
 z=motorH[i]
 spine=cham(box((0,-9.35,78.8),(7.35,9.35,153.),3,'|X'),.5,'>X')
 for h in (84.9,146.4):spine=spine.cut(cyl((-1,0,h),X,1.73,12),cyl((5.,0,h),X,3.35,6))
 yy=K[i]-5
 bot,hi=sorted([z+flip[i]*k for k in (-10.95,21.55)])
 low=bot-.25;high=hi+.35
 # Factory ear holes face the back. A pair of self-tapping screws captures the ears.
 plate=box((5.35,yy-5,low),(24.25,yy,high),1.25,'|Y')
 plate=plate.cut(box((9.13,yy-6,bot+4.58),(21.97,yy+1,hi-4.58),.62,'|Y'))
 for h in [-8.6,19.2]:plate=drill(plate,shaftX,z+flip[i]*h,yy-6,yy+1,1.015)
 # Centered web; clear the two T-nut screw paths.
 for ht in (146.4,84.9):
  plate=plate.cut(cyl((5,0,ht),X,3.35,3))
 plate=plate.fuse(spine).clean()
 return plate
def frameA():
 p=frame(0)
 # Low, slotted C seat captures a thin-walled plain bearing on the pin.
 guidepad=box((26.25,19.4,97.2),(37.5,29.74,119.5),1.9)
 brace=xy([(21.4,6.8),(27.,6.8),(35,18.1),(35,23.2),(28.05,23.2),(21.4,14)],99,17.4)
 post=box((22.2,6.8,99),(26.6,13.75,129),.8)
 skirt=box((22.2,6.8,123.6),(26.6,11.8,144.),.8)
 p=p.fuse(guidepad,brace,post,skirt).clean()
 p=p.cut(cyl((pinX,pinY,96.5),Z,2.007,24))
 return p.clean()
def frameB():
 g=frame(1)
 # triangular bridge to the upper post fastening
 w=xz([(5.8,104),(14,107.03),(7.3,135.8),(5.8,135.8)],6.45,2.8)
 return g.fuse(w).clean()
def frameC():
 p=frame(2)
 # Single continuous gusset, an axial reaction pad and a downward stop.
 web=xz([(5.2,81),(14,79),(23,90.1),(23,96.00),(9.4,96.00),(5.2,98.25)],4.5,3.05)
 web=web.cut(cyl((4.5,0,84.9),X,3.35,24))
 hub=rc(px,pz,6,4.65,16.05)
 foot=box((22.3,10.3,88.95),(27.8,25.5,91.65),.6)
 foot=foot.fuse(box((18.8,6.2,89.5),(27.8,13.4,95.75),.65))
 pad=box((22.35,25.41,89.2),(26.2,28.15,96.6),.45)
 g=p.fuse(hub,web,foot,pad).clean()
 return drill(g,px,pz,10,23,1.52)
@lru_cache(None)
def constants(i):
 g=[('Post bracket',[frameA,frameB,frameC][i](),graph),('MG90S',place(motor(),i),black)]+fixed()[2:4]+hardware()[:2]
 for j,h in enumerate([-8.6,19.2]):
  g.append(('Ear screw '+str(j+1),screw((shaftX,K[i]-2.62,motorH[i]+flip[i]*h),Y,1,7,2.03,1.54,.82),steel))
 for n,o,c in fixed()[6:8]:g.append((n,place(o,i),c))
 if i==0:
  g.append(('Pin bearing',tube((pinX,pinY,97.5),Z,2.,1.54,22),brass))
 if i==2:
  g.append(('Shoulder pivot',screw((px,25.36,pz),Y,1.5,12,2.83,1.68,1.15),steel))
 return g
def Afix():
 # Collar with radial grub screw and axial spring
 h=fil(cyl((pinX,pinY,126.8),Z,4.65,5.80),.36,'not |Z')
 h=h.cut(cyl((pinX,pinY,125.8),Z,1.515,8),cyl((pinX,pinY,129.7),X,1.26,7))
 grub=cyl((pinX+1.5,pinY,129.7),X,1.235,3)
 p=xy([(.74*cos(j*pi/3),.74*sin(j*pi/3)) for j in range(6)],0,1.7).rotate((0,0,0),Y,90).translate((pinX+3.6,pinY,129.7))
 return [('Axial pin',guide(pinX,pinY,82.6,50.),steel),('Collar',h,colors[0]),('Collar screw',grub.cut(p),gray)]
def pinboss():
 return cham(box((29.9,22.1,94.6),(35.62,29.90,100.6),.8),.24,'not |Z').cut(cyl((pinX,pinY,93.9),Z,1.515,8))
def Bfix():
 z=motorH[1];y=K[1]+5.5
 v=cross(shaftX,z,y,2.15,28.2,97.65,3.6,2.92)
 v=v.fuse(rc(shaftX,z,y-.36,3.60,2.51),box((27.4,y,94.76),(33.5,24.6,100.5),.5),pinboss()).clean()
 v=drill(drill(v,shaftX,z,y-1,y+3,1.12),shaftX,z,y-.7,y+1.5,2.415)
 return [('Direct cranked horn',v,colors[1]),('Horn pin',guide(pinX,pinY,82.6,18),steel)]
def Cfix():
 # Rocker with a captive crank pin and a built-in seat at the working end
 y=22.05
 a=radians(beta0);u,v=cos(a),sin(a)
 main=xz([(px-2.5,pz+1),(px+1,pz-2.9),(21.4,91.65),(27.4,91.65),(33.9,95.2),(33.8,100.4),(26.5,100.4),(17,93.5)],y,3.31)
 main=main.fuse(rc(px,pz,y,4.05,3.31),pinboss(),cross(px,pz,y,3.31,px+42*u,pz+42*v,3.6,3.55)).clean()
 slot=cross(px+33.75*u,pz+33.75*v,y-.5,4.5,px+41.25*u,pz+41.25*v,1.65)
 main=drill(main.cut(slot),px,pz,21.5,27,1.57)
 # central clearance groove for pin
 main=main.cut(cyl((pinX,pinY,93.9),Z,1.515,8))
 return [('Slotted rocker',main,colors[2]),('Rocker pin',guide(pinX,pinY,82.6,18),steel)]
def Cdrive():
 z=motorH[2];y=K[2]+5.5
 g=cross(shaftX,z,y,2.15,shaftX+R,z,3.6,2.6).fuse(rc(shaftX,z,y-.36,3.60,2.51)).clean()
 g=drill(drill(g,shaftX,z,y-1,y+3,1.12),shaftX,z,y-.7,y+1.5,2.415)
 g=drill(g,shaftX+R,z,y-1,y+3,1.5)
 return [('Drive link',g,red),('Slot follower',screw((shaftX+R,25.55,z),Y,1.49,7.3,2.65,1.42,1.1),steel)]
@lru_cache(None)
def members(i):
 if i==0:return [('crank',n,place(g,0),c) for n,g,c in moving()[:3]]+[('slide',*v)for v in Afix()]
 if i==1:return [('crank',*v)for v in Bfix()]
 return [('rocker',*v)for v in Cfix()]+[('driver',*v)for v in Cdrive()]
def variant(i,h=0,coils=True):
 if i==3:
  return [('fixed' if j<10 or j>=19 else 'twin' if j<13 else 'linear' if j<17 else 'spring',n,g,c) for j,(n,g,c)in enumerate(pose(h,coils))]
 parts=[('fixed',n,g,c)for n,g,c in constants(i)]
 for t,n,g,c in members(i):
  if t=='slide':g=g.translate((0,0,h))
  elif t=='rocker':g=turn(g,px,pz,angPin(px,pz,h))
  elif t=='driver':g=turn(g,shaftX,motorH[i],phi(h))
  else:g=turn(g,shaftX,motorH[i],toRot(h)[i])
  parts.append((t,n,g,c))
 if i==0 and coils:parts.append(('spring','Return spring',helixpin(7.3+h),steel))
 return parts
def clash(i,h,coils=0):
 v=variant(i,h,coils)
 for j,(t,n,g,c) in enumerate(v):
  if not g.isValid() or len(g.Solids())!=1:print('ERROR',i,n,g.isValid(),len(g.Solids()))
  a=bounds(g)
  for k,(t2,m,b,d) in enumerate(v[:j]):
   if t2==t=='fixed' and h!=0:continue
   bb=bounds(b)
   if min(a[3:]-bb[:3])<1e-5 or min(bb[3:]-a[:3])<1e-5:continue
   q=g.intersect(b);vol=q.Volume()
   if abs(vol)>.0001:print('HIT',i,h,n,m,round(vol,4),bounds(q),flush=True)
 print('checked',i,h,len(v),flush=True)
if __name__=='__main__':
 for i in range(3):
  print('i',i,'end angles',toRot(13),phi(0),phi(13),flush=True)
  for h in (0,6.5,13):clash(i,h)
