from model import *
from shapely.geometry import LineString,Point
for name,g,x,y,z,d,od in [('Fixed',post(True),33,14.75,136.7,-1,5),('Moving',carriage(True),7,14.75,110.7,-1,5),('GuideA',carriage(True),11,9.75,101,1,5),('GuideB',carriage(True),20,9.75,110,1,5),('Clamp',carriage(True),nx,17.95,98.55,1,3.6),('Roller',carriage(True),nx,14.75,107.6,-1,5)]:
 m=mesh(g,.01);ss=[]
 for depth in np.linspace(.012,od-1 if od==5 else 3,12):
  u=m.section([0,1,0],[x,y+d*depth,z])
  ds=sorted(LineString(v[:,[0,2]]).distance(Point(x,z))for v in u.discrete)
  ss.append(ds[1]-od/2)
 print(name,'min',round(min(ss),3),'clear from mouth at diameter',[(w,round(cyl((x,y-d*.02,z),(0,-d,0),w/2,22).intersect(g).Volume(),4))for w in [4.,4.6,6.,7.]])
for i in (-.3,-.25,-.15,0,.1,.25,1,4,6.5,10,13):
 g=carriage().translate(tuple(slide(i)))
 print(i,'gap vs body',round(post().distance(g),4),post().intersect(g).Volume())
