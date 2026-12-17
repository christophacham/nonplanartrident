from prod import *
from shapely.geometry import LineString,Point
for name,g,x,y,z,d,od in [('Lower',body(True),15.55,1.68,93.15,1,5),('Upper',body(True),15.55,1.68,131.45,1,5),('Pivot',body(True),11,21.5,84,-1,5),('Clamp',rock(True),pinCX,22.05,98.23,1,3.6),('Follower',adapter(True),33.05,20.55,107,-1,3.6)]:
 m=mesh(g,.01);ss=[]
 for depth in np.linspace(.012,od-1 if od==5 else 3,11):
  u=m.section([0,1,0],[x,y+d*depth,z])
  ds=sorted(LineString(v[:,[0,2]]).distance(Point(x,z))for v in u.discrete)
  ss.append(ds[1]-od/2)
 print(name,'min',round(min(ss),3),'clear from mouth at diameter',[(w,round(cyl((x,y-d*.02,z),(0,-d,0),w/2,27).intersect(g).Volume(),4))for w in [4.,5.,6.,7.]])
for h in [0,13]:
 pts=poseC(h)
 for idx in [6,9,13,15,19,21]:
  part=pts[idx][1];b=bounds(part)
  if idx==19:ax=np.array([0,-1,0]);p0=[(b[0]+b[3])/2,b[1],(b[2]+b[5])/2]
  else:ax=np.array([0,1,0]);p0=[(b[0]+b[3])/2,b[4],(b[2]+b[5])/2]
  tool=cyl(np.array(p0)+.01*ax,ax,.53 if idx==19 else .9 if idx==21 else 1.16,38)
  hit=[n for j,(n,g,c)in enumerate(pts) if j!=idx and tool.intersect(g).Volume()>.001]
  print(h,idx,'blocked',hit)
