from space import *
from yframe import topScrew,stadium,box,ax,one,post,tr,turn,zero,X,Y,Z
from parts import bb
from forks import basis,put,moving
ROOT=np.array([-217.204,333.,-376.])
e=np.array([1.,.095,0.]);e/=np.linalg.norm(e);u=np.cross(eZ,e)
Bx=-2.9;Bz=0.7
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
 # Datum -205. One printed, direct-to-slot arm. Reuse exit cradle and both strap positions.
 flange=tr.poly('YZ',[(237.5,-328),(237.5,-314),(279.,-314),(279.,-328)],205,212,5.8)
 cradle=extra(164).intersect(box(-270,-235,256.,285,-331,-305))
 web=tr.poly('XY',[(-264,257),(-212,238.5),(-205,243),(-205,274),(-212,278),(-264,282.1)],-328,-320,5.8)
 # Taper toward cradle; allow access to both fastener heads
 ramp=tr.poly('XZ',[(-265,-320),(-247,-320),(-216,-328),(-203,-328),(-203,-310),(-265,-310)],-294,-230)
 web=web.fuse(tr.poly('XY',[(-264,257),(-212,238.5),(-205,243),(-205,274),(-212,278),(-264,282.1)],-320,-316.55,5.8)).clean().intersect(ramp)
 g=flange.fuse(cradle,web).clean()
 for y in (244.5,272.):
  g=g.cut(ax(-217,-203,y,-321,2.68),ax(-241,-212,y,-321,5.4))
 return one(g)
@lru_cache(None)
def fork():
 from forks import profile,round_pts
 q=tr.shapeplan(True,1.55)
 pts=[(x-20,y)for x,y in q[:6]]+[(-53,19.8),(-9,13),(12,13),(12,-13),(-9,-13),(-54,-20),(-84,-22.85),(-108,-35.1),(-145.9,-35.1)]
 pts[0]=(-145.9,-20.0003);pts[2]=(-119.3,-11.2);pts[3]=(-119.3,11.4)
 ends=[(1.6,[pts[0],pts[1],pts[-1]]),(4,[pts[2],pts[3],pts[4],pts[-2]]),(17,[pts[5],pts[-3]]),(22,[pts[6],pts[-4]]),(26,[pts[7],pts[-5]])]
 w=cq.Workplane('XY',origin=(0,0,-18)).polyline(pts).close().extrude(55)
 # Extend the flat rear pad to restore the entire mounting pattern. Keep earlier fillets elsewhere.
 skin=round_pts(w,ends,'Z').intersect(profile(True))
 old=geom('lift',119)
 extension=put(skin.intersect(box(-149,-132,-40,-10,-19,32)),2)
 # Merge with previous end. Match the existing edge blend at the seam.
 tool=[cut.translate((-20,0,18)) for cut in tr.hardware(True)]
 extension=put(one(skin.intersect(box(-149,-132,-40,-10,-19,32)).cut(*tool)),2)
 g=old.fuse(extension).clean()
 # Diagonal tie passage. Exit opens on the underside and outer wall.
 plane=cq.Workplane('XZ',origin=(0,1.8,0)).polyline([(-6,14.8),(-6,18.2),(18.2,-6),(14.8,-6)]).close().extrude(3.6)
 slot=tofork(plane.val())
 seat=tofork(cq.Solid.makeCylinder(4.7,22,(Bx,-11,Bz),Y))
 return one(g.cut(slot,seat))
def ties():
 return []
if __name__=='__main__':
 for fun in (compact,fork):
  try:
   g=fun();print(fun.__name__,g.Volume(),bb(g),g.isValid());g.exportBrep(fun.__name__+'.brep')
  except:
   import traceback;traceback.print_exc()
