from fromdirect import *
for idx in [2,3]:
 x=-380 if idx==2 else -10.0006;s=1 if idx==2 else -1
 r=dict(read('6020 hardware'))
 m=tr.load('directCAD%d.stl'%idx)
 cm=tr.collision.CollisionManager()
 cm.add_object('fixed',m)
 for j in range(2):
  z=-551.9218;y=157.5+75*j+(idx-2)*.375
  cutter=tr.creation.cylinder(radius=27.5,segment=np.array([[x+s*(1 if idx==3 else 10),y,z],[x+s*(11 if idx==3 else 20),y,z]]),sections=144)
  d=cm.min_distance_single(cutter)
  print(idx,j,'blade gap',d)
  if idx==3:
   g=tr.collision.CollisionManager();g.add_object('spacer',r['Right 6020 spacer - '+['front','rear'][j]+' 1 mm'])
   print('radial',g.min_distance_single(cutter))
  assert d>.99
 for key,p in r.items():
  if 'screw' not in key or ((p.centroid[0]<-200)!=(idx==2)):continue
  center=p.bounds.mean(axis=0)
  driver=tr.creation.cylinder(radius=1.6,segment=np.array([[x-s*6,*center[1:]],[x-s*40,*center[1:]]]),sections=64)
  d=cm.min_distance_single(driver)
  assert d>.1,(idx,key,d)
 print('driver clear',idx)
