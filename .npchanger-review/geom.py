"""Local R2 prototype. mm from tip, rear +Y, up +Z. Packaging geometry only."""
import numpy as np, trimesh as tm, cadquery as cq, pickle, sys, math
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
from scipy.interpolate import CubicSpline
from math import sin,cos,pi
here=Path(__file__).resolve().parent
root=here.parent
out=root/'outputs/R2 250/Toolchanger review'
def get(k):return pickle.load(open(here/(k+'.pkl'),'rb'))
def save(k,d):pickle.dump(d,open(here/(k+'.pkl'),'wb'))
black='232A33'; dark='343D47';gray='4D5B68'; steel='98A9B9'; silver='C6D1D9';red='DB172B'; wine='98162C';gold='DD9640';teal='13AAA4';copper='BC7243';wire='E7A03B'; white='F3F0DE'
colors=[teal,red,red,red,teal]
codes='BZHMP'
tips=[-120,-60,0,60,120]
Z=-215.45
Y=64
class Group(list):
 def put(self,name,col,m):
  if isinstance(m,cq.Shape):
   vs,fs=m.tessellate(.035,.25)
   m=tm.Trimesh([t.toTuple() for t in vs],fs)
   if m.volume<0:m.invert()
  self.append((name,col,m))
 def attach(self,o,p=(0,0,0),prefix=''):
  for n,c,m in o:self.append((prefix+n,c,m.copy().apply_translation(p)))
 def cube(self,name,col,cen,dim,rad=0,axis='Y'):
  self.put(name,col,box(tuple(cen),tuple(dim),rad,axis))
 def pin(self,name,col,p,q,r,a=32):
  self.put(name,col,tm.creation.cylinder(radius=r,segment=np.array([p,q]),sections=a))
 def Y(self,name,col,x,y,z,r,l,a=32):self.pin(name,col,(x,y,z),(x,y+l,z),r,a)
 def Z(self,name,col,x,y,z,r,l,a=32):self.pin(name,col,(x,y,z),(x,y,z+l),r,a)
 def bolt(self,x,y,z,r=2.2):
  self.Y('Socket cap',steel,x,y-1,z,r,1.4)
  self.Y('Hex',black,x,y-1.05,z,r*.54,.08,6)
 def wire(self,n,c,p,r,steps=38,ribs=0):
  self.put(n,c,hose(p,r,steps,ribs))
 def filtered(self,patt):return Group([v for v in self if patt(v[0])])
@lru_cache(None)
def box(cen,dim,rad=0,axis='Y'):
 g=cq.Workplane().box(*dim)
 if rad:g=g.edges('|'+axis).fillet(rad)
 return g.val().translate(cen)
def hose(v,r,steps=38,ribs=0):
 v=np.array(v,float)
 d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(v,axis=0),axis=1))]
 f=CubicSpline(d,v,bc_type='natural')
 k=np.linspace(0,d[-1],steps);p=f(k);u=f(k,1);u/=np.linalg.norm(u,axis=1)[:,None]
 x=np.empty_like(p);x[0]=np.cross(u[0],[.52,.27,.92]);x[0]/=np.linalg.norm(x[0])
 for i in range(1,len(k)):
  x[i]=x[i-1]-u[i]*u[i].dot(x[i-1]);x[i]/=np.linalg.norm(x[i])
 y=np.cross(u,x);n=24 if r>3 else 12
 a=np.arange(n)*2*pi/n
 radial=(x[:,None,:]*np.cos(a)[None,:,None]+y[:,None,:]*np.sin(a)[None,:,None])
 pts=p[:,None,:]+(r+np.sin(k*2*pi/2.5)*ribs)[:,None,None]*radial
 lo=np.arange(n*len(p)).reshape(-1,n)[:-1];rr=np.roll(lo,-1,axis=1)
 faces=np.vstack([np.stack([lo,rr,lo+n],axis=-1).reshape(-1,3),np.stack([rr,rr+n,lo+n],axis=-1).reshape(-1,3)])
 return tm.Trimesh(pts.reshape(-1,3),faces,process=False)
def newhead():
 a=Group()
 q=get('side')
 a.put('V9 right duct',dark,q)
 a.put('V9 left duct',dark,q.copy().apply_scale([-1.,1.,1.]))
 a.cube('MGN12 saddle',black,(0,29.37,53),(49,10.74,45),4)
 a.cube('Receiver',gray,(0,22.75,61.5),(36,4.5,83),4)
 for j in [-1,1]:
  a.cube('Duct support',dark,(j*21.35,20,49),(8.3,10.8,50),2)
  a.cube('Catch',gold,(j*18.8,16.9,85),(5,11.4,18),2)
  a.Y('Cam',steel,j*18.8,10.3,85,2,2)
  a.cube('Seat extension',dark,(j*20,27.5,82),(8,6,25),2)
  a.cube('Upper socket',gray,(j*31.75,7.2,101.75),(15.25,15.9,6),2,'Z')
  a.wire('Proposed rear manifold',dark,[(j*31.75,7.2,103),(j*31.7,7.7,110),(j*28,11,117),(j*17,18,121),(0,27,121)],7.55,42)
  a.cube('Anchor',dark,(j*28,16.7,87),(12,5,12),1.5)
  for h in [45,69]:a.bolt(j*20.8,14.8,h,2.4)
 a.wire('Rear inlet',dark,[(0,23,121),(0,32,121),(0,44,121)],10,12)
 a.Y('Clamp',red,0,39,121,10.65,6)
 a.Y('Hose cuff',black,0,45,121,9,7)
 a.cube('Common drive motor',black,(-5,38,87),(34.2,25,34.2),4)
 a.cube('Gearbox',gray,(-5,28,87),(35,5,35),4)
 a.Y('Axial drive',steel,-5,18.65,87,5.6,9)
 a.Y('Floating key',gold,-5,17.4,87,4.3,1.3,6)
 for x,z in [(-9,32),(9,32),(7.5,96)]:
  tilt=math.atan2(x-2.5,z-53.33)
  v=np.array([sin(tilt),0,cos(tilt)])
  for j in [-1,1]:
   mid=np.array([x,20.915,z])+2.1*j*np.array([cos(tilt),0,-sin(tilt)])
   a.pin('Kinematic rollers',silver,mid-v*3,mid+v*3,1.12)
 return a
def gear(a,x,z):
 a.Y('Hob axle',steel,x,-10,z,2,27)
 a.Y('Hob',silver,x,-4,z,4.2,8)
 a.Y('Drive wheel',gold,x,-8.7,z,4.55,3.8)
 for h in np.arange(14)*pi/7:
  a.Y('Tooth',gold,x+4.67*np.cos(h),-8.7,z+4.67*np.sin(h),.57,3.8,6)
def cart(k,hot,face,fan=True):
 a=Group();s=face[k]+.001
 for n,c,m in hot[k]:
  col={'252f3b':black,'202835':black,'a1aeb8':steel,'8ca2b0':silver,'a7967c':steel,'d5a456':gold,'c68254':copper}.get(c,c)
  a.put('Core '+n,col,m)
 # Only the old DD20 Bambu sample has a measured bolt pattern.
 bfront=15.76 if k=='B' else 14.5
 spine=box((0,(18+bfront)/2,62),(24,18-bfront,77),2.5)
 spine=spine.cut(cq.Solid.makeCylinder(5.95,9,(-5,13,87),(0,1,0)))
 if k=='B':
  for xx,zz in [(-5.943,39.812),(5.803,39.812),(-.052,29.429)]:
   spine=spine.cut(cq.Solid.makeCylinder(1.7,7,(xx,13,zz),(0,1,0)))
   a.Y('H2 seat axis',steel,xx,15.42,zz,1.49,2.58)
 a.put('Cartridge spine',gray,spine)
 for j in [-1,1]:
  a.cube('Lock land',steel,(j*15.5,11,85),(1.5,6.5,11),.55,'Z')
 for x,z in [(-9,32),(9,32),(7.5,96)]:
  a.put('Datum ball',silver,tm.creation.icosphere(subdivisions=2,radius=2.55).apply_translation([x,17.9,z]))
 # Filament guide, side channel and upper pilot recess.
 recess=box((13,1.75,60),(7.4,11.5,46),1.2,'Z')
 b=box((0,2,(74.5+s)/2),(23.5,25.4,74.5-s),2,'Z')
 if k=='B':
  b=b.cut(box((0,13.15,46),(19,6,4.5),.5,'Y'))
  b=b.cut(cq.Solid.makeCylinder(2.55,3.50,(0,0,s-.1)))
  b=b.fuse(box((0,14,61),(21,3.5,24),.8,'Y'))
 b=b.cut(recess).cut(cq.Solid.makeCylinder(1.2,37,(0,0,43)))
 a.put('Seat block',dark,b)
 a.put('Seat collar',teal,box((0,1.7,s+1.5),(24,25.2,3),1,'Z').cut(recess).cut(cq.Solid.makeCylinder(2.65,4,(0,0,s-.1))))
 if k=='B':
  # Thermal sheet behind three mounting points. Recessed into the conceptual spine.
  a.cube('Insulation reference',copper,(0,15.59,35),(17.85,.34,20),2)
 a.cube('Gear cassette',black,(0,3.5,87.75),(30,22,26.5),3.7)
 a.cube('Trim',red,(0,-9.1,87.75),(30.4,4,26.5),3.7)
 a.cube('Window',black,(0,-11.35,87.5),(24,1,14.7),3.3)
 for x in [-5,5]:
  gear(a,x,87)
  a.Y('Hob hub',gray,x,-12.1,87,4.5,.3)
  a.Y('Hub bolt',steel,x,-12.3,87,1.75,.3,6)
 for x in [-10,10]:
  a.Y('Rack stud',steel,x,-19,97,1.9,8)
  a.Y('Stud head',gold,x,-21,97,2.95,2)
  a.bolt(x,-11.1,77,1.75)
 a.Y('Coupling',gold,-5,14.25,87,5.6,2.85)
 a.Z('Collet',steel,0,0,100.75,4.85,4)
 a.Z('PTFE clip',teal,0,0,104.5,5.2,1.65)
 a.Z('Ferrule',black,0,0,106.15,3.75,1.25)
 a.cube('Harness strain relief',black,(9,1,102.5),(7.25,8,5),1.5,'Z')
 a.Z('Wire sleeve',wire,9,1,104.5,3,4)
 # Paired cable envelopes end outside the hotend. The final crimp and strain relief are tool-specific.
 for y,n,c0 in [(-1.9,'Sensor lead',wire),(1.9,'Heater lead',wine)]:
  p=[(9+y*.55,1,104),(10+y*.55,4,91),(11.3,y,76),(11.35,y,70)]
  if k=='B':p+=[(11.3,y,57),(11.3,y,48),(11.2,y+5.5,43),(10.6,11+y*.57,35),(10.6,11+y*.57,23),(10.6,11+y*.57,16),(9.15,11+y*.57,12.0),(6.3,11+y*.57,11.0),(1.0,11+y*.57,11.25)]
  elif k in 'HXG':p+=[(13.1,y,min(66,s+1)),(13.1,y,s-5),(13.1,y,s-14),(12.9,y,s-23),(12.9,y,s-26)]
  else:p+=[(12.7,y,min(67,s+1)),(12.75,y,s-5),(12.7,y,s-14),(11.85,y,max(s-24,18)),(11.55,y,max(s-26,16))]
  a.wire(n,c0,p,.84,70)
 if k=='B':
  a.wire('Fan return',teal,[(-10,-16.2,42),(-9,-14,48),(-8,-13.8,55),(-8,-13.9,68),(-7,-12.6,73),(-1,-10.5,77),(8,-5,78),(8,1,103)],.69,62)
  a.cube('Loom clamp',gray,(10.8,1,61),(4.7,8.8,4.5),.85,'Z')
  a.cube('Service plug envelope',teal,(10.3,4,81),(7,10,6),1.4,'Z')
 if fan:
  f={'Z':38.5,'B':38.1,'E':38,'M':48,'A':40,'V':42,'P':43,'H':45,'R':51,'G':60.5,'X':50}[k]
  for j in [0,1]:a.put('Heatsink fan',black if j==0 else '252E38',get('fan'+str(j)).apply_translation((0,0,f)))
  for side in [-1,1]:
   a.cube('Side rail',red,(side*13.35,-20,(75+f-9)/2),(1.2,14,75-f+9),.5,'Z')
   a.cube('Fan anchor',red,(side*13.08,-11,71.5),(1.95,14,5.0),.85,'Z')
   for h in [f-10,f+10]:a.bolt(side*10,-28,h,1.72)
  # Removable face mask, narrow enough for the existing side entries
  cover=box((0,-27.86,(f-13.7+74)/2),(27.9,2.24,74-f+13.7),3.65)
  cover=cover.cut(cq.Solid.makeCylinder(11.55,5,(0,-30,f),(0,1,0)))
  a.put('Face',red,cover)
  for j in range(0 if k=='G' else 3):
   a.wire('Wave',black,[(x,-29.01,(74+f+12)/2+2.1*(j-1)+.58*cos(x*pi/6)) for x in np.linspace(-6,6,15)],.58,28)
 return a
def dock():
 a=Group()
 for j in [-1,1]:
  a.cube('Dock arm',gray,(j*13.8,-36.45,48),(3.5,6,96),1.4)
  a.cube('Pad shoulder',dark,(j*13.8,-36.45,4),(4.25,6.8,12),1.4)
 a.cube('Lower tie',dark,(0,-36.45,-2.2),(31.8,7.1,4.4),1.45,'Z')
 a.cube('Shoe',black,(0,-24,-2.55),(12,53,3.6),1.4,'Z')
 a.cube('Wipe pad',copper,(0,-2,-.42),(12,11,.84),.4,'Z')
 a.cube('Backer',gray,(0,-31,95.7),(33,5,27),3)
 for j in [-1,1]:
  a.cube('Dock fork',gray,(10*j,-25.2,97),(9,7.7,13),1.45)
  a.Y('Catch socket',steel,10*j,-21.5,97,3.4,.48)
  a.cube('Retention finger',gold,(10*j,-17.75,92.66),(6,4.4,2.65),.85)
 a.cube('Sensor',teal,(0,-25,99),(7,8,6),1)
 return a
def beam():
 a=Group()
 a.cube('Tool bar',black,(0,-42,95),(331,16,22),2.1,'X')
 for z in [88,102]:
  a.cube('Anodized edging',gray,(0,-50.1,z),(331,1,1.4),.48,'X')
 for i,x in enumerate(tips):
  a.attach(dock(),[x,0,0],str(i)+' ')
  a.cube('Bay red plate',red,(x,-50.55,95),(33,2.0,15),2)
  for j in [-1,1]:a.bolt(x+j*12.25,-51.75,95,1.8)
  for j in range(i+1):a.cube('Index',silver,(x+(j-i/2)*3.15,-51.65,95),(1.75,.4,7.6),.75)
 return a
def frame(variant):
 a=Group()
 for j in [-1,1]:
  if variant=='Lift':
   a.cube('Riser',dark,(j*179,23,207),(11,18,239),1.45,'Z')
   a.cube('Lift rail',steel,(j*179,13.8,207),(9,3.8,239),.9,'Z')
   a.cube('Synchronous belt',black,(j*172.4,37,209),(3.2,3,224),1,'Z')
   for h in [94,322]:
    a.pin('Pulley',gold,(j*178,33,h),(j*178,41,h),5.6)
   a.cube('Top trunnion',red,(j*179,26.2,326),(22,31.4,14),2.5)
   a.cube('Rail clamp',red,(j*181.8,12,185),(7,4,19),1.5)
  else:
   a.cube('Fixed support',dark,(j*179,-59,95),(12,96,18),1.5,'Y')
   a.cube('Linear slide',steel,(j*172,-59,95),(6,96,11),1.5,'Y')
   a.cube('Front cheek',red,(j*190,-19,95),(16,18,36),3)
   a.cube('Belt drive',black,(j*179,-100,107),(16,18,28),2.8,'X')
   a.bolt(j*190,-28,105)
   a.bolt(j*190,-28,85)
 if variant=='Lift':
  a.pin('Sync shaft',steel,(-179,37,322),(179,37,322),3.5)
  a.cube('Brake drive',black,(199,37,322),(33,35,35),3.3,'X')
 else:
  a.pin('Sync shaft',steel,(-179,-102,116),(179,-102,116),3.0)
 return a
def moving(variant):
 a=beam()
 for j in [-1,1]:
  if variant=='Lift':
   a.cube('Slider',red,(j*169.5,-42,98),(7.7,18,20),1.6)
   a.cube('Belt clamp',gray,(j*168.4,-30,109),(4.8,13,13),1.4)
  else:a.cube('Inner slide',red,(j*166,-73,95),(6,76,18),1.2,'Y')
 return a
if __name__=='__main__':
 hot=get('hot');face=get('face')
 for k in 'BZHMPXG':
  c=cart(k,hot,face);save(k,c);print(k,len(c),flush=True)
 save('head',newhead());save('lift',moving('Lift'));save('tray',moving('Tray'))
