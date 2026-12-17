import trimesh as tr,numpy as np
from math import sin,cos,pi
body=tr.load('live.stl')
m=tr.collision.CollisionManager()
m.add_object('tray',body)
for n in ['leftshell','rightshell','leftpad','rightpad','../flush/end2','../flush/end3','../ideas/plug1','../ideas/plug4','../ideas/plug7','../ideas/plug10']:
 e=tr.load(n+'.stl');print(n,round(m.min_distance_single(e),4))
for hand,d in [('left',-1),('right',1)]:
 g=tr.load(hand+'shell.stl');g.fill_holes()
 cm=tr.collision.CollisionManager();cm.add_object(hand,g)
 for x,y,z,Z,r in [(168,0,-526.06,-523.001,2.75),(168,0,-547,-525,1.55),(195,19,-591,-530,2.45)]:
  k=tr.creation.cylinder(radius=r,height=Z-z,sections=60).apply_translation([d*x,y,(Z+z)/2])
  print(hand,x,y,r,cm.min_distance_single(k))
 dist=[]
 for t in range(-35,36,2):
  a=pi*t/180
  t=tr.creation.cylinder(radius=1.55,segment=[[d*168,0,-544],[d*(168-30*cos(a)),30*sin(a),-544]],sections=64)
  dist.append(cm.min_distance_single(t))
 print('swing',hand,min(dist))
