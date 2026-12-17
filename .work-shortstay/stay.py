from space import *
from yframe import topScrew,stadium,box,ax,one,post,tr,turn,zero,X,Y,Z
from parts import bb
from forks import basis,put,moving
ROOT=np.array([-216.444,325.,-376.])
e=np.array([1.,.095,0.]);e/=np.linalg.norm(e);u=np.cross(eZ,e)
Bx=-3.95;Bz=0.5
B=ROOT+Bx*e+Bz*eZ
def tofork(s):return s.rotate(zero,Z,math.degrees(math.atan(.095))).translate(tuple(ROOT))
def updated(i,row):
 n,c,m,l,g=row
 if i in (114,117,178,191):return None
 if i in (113,116):
  y=244.5 if i==116 else 272.
  return ('Stay slot nut M5 '+str(i+1),c,m,l,g.translate((0,y-(196.8 if i==116 else 243.8),0)))
 if i in (115,118):
  y=244.5 if i==118 else 272.
  return ('Stay M5x12 '+str(i+1),c,m,l,topScrew(0,y,0,12).rotate(zero,Y,-90).translate((-212,0,-321)))
 if i==24:return ('Compact cable stay 025','345469',m,l,compact())
 if i==119:return (n,c,m,l,fork())
 if i in (151,242):return ('Rear guide M3x10 '+str(i+1),'bac9d2',m,'structure',g)
 if i in (184,217):return ('Rear guide M3x10 '+str(i+1),'bac9d2',m,'structure',geom('lift',242 if i==184 else 151).translate((0,-15,0)))
 return row
@lru_cache(None)
def compact():
 flange=tr.poly('YZ',[(237.5,-328),(237.5,-314),(279.,-314),(279.,-328)],-212,-205,5.8)
 # trim the existing tie saddle to the four strap slots and a radiused heel.
 cradle=extra(164).intersect(box(-270,-235,261.1,285,-330,-305))
 wing=tr.poly('XY',[(-264,257.6),(-245,251.3),(-206,250.7),(-206,265.8),(-241,265.8),(-248,266),(-264,266)],-326,-315.55,3.3)
 draft=tr.poly('XZ',[(-271,-320),(-245,-320),(-217,-326),(-202,-326),(-202,-308),(-271,-308)],-286,-225)
 wing=wing.intersect(draft)
 wing=wing.cut(box(-269,-241.,261.1,278,-316.38,-306))
 g=flange.fuse(wing,cradle).clean()
 g=one(g.cut(*[t for y in (244.5,272.) for t in (ax(-218,-202,y,-321,2.68),ax(-243,-212,y,-321,5.35))]))

 eds=[ed for ed in g.Edges() if abs(ed.Center().x+212)<1e-4 and abs(ed.Center().z+315.55)<.001 and ed.Length()>6]
 return one(cq.Workplane(obj=g).newObject(eds).fillet(1.15).val())
@lru_cache(None)
def fork():
 from root_new import formed
 g=put(formed(2),2)
 # Diagonal tie passage. Exit opens on the underside and outer wall.
 plane=cq.Workplane('XZ',origin=(0,1.8,0)).polyline([(-6,14.8),(-6,18.2),(18.2,-6),(14.8,-6)]).close().extrude(3.6)
 slot=tofork(plane.val())
 seat=tofork(cq.Solid.makeCylinder(4.65,22,(Bx,-11,Bz),Y))
 return one(g.cut(slot,seat))
def loop2d():
 # Rounded tie centreline wrapping the bundle and integrally printed corner bridge
 ctr=np.array([Bx,Bz]);rad=5.00
 a=np.array([-1.35,11.85]);b=np.array([11.85,-1.35])
 def phi(q,w):
  dx=q-ctr
  return np.arctan2(dx[1],dx[0])+w*np.arccos(rad/np.linalg.norm(dx))
 ta=phi(a,1);tb=phi(b,-1)+2*np.pi
 seg=lambda f:tuple(ctr+rad*np.array([np.cos(f),np.sin(f)]))
 return (cq.Workplane('XZ').moveTo(*a).lineTo(*seg(ta)).threePointArc(seg(.5*(ta+tb)),seg(tb)).lineTo(*b).close().val(),b,np.array(seg(tb)))
@lru_cache(None)
def band():
 path,b,t=loop2d()
 def wall(d):
  w=path.offset2D(d)[0]
  g=cq.Solid.extrudeLinear(w,[],(0,2.5,0)).translate((0,-1.25,0))
  return g
 a1,a2=sorted([wall(.45),wall(-.45)],key=lambda q:-q.Volume())
 g=a1.cut(a2)
 u2=(b-t)/np.linalg.norm(b-t);p=t+u2*6.5
 latch=cq.Workplane('XY').box(4.5,4.4,3.2).edges().fillet(.48).val().rotate((0,0,0),(0,1,0),-math.degrees(np.arctan2(*u2[::-1]))).translate((p[0]+1.3*u2[1],0,p[1]-1.3*u2[0]))
 return tofork(one(g.fuse(latch)))
def ties():
 return [('Rear tie 2.5 mm','d59836','z2','saddle',band())]
