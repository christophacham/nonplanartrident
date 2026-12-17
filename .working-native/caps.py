from pathlib import Path
import json,trimesh as tr,pickle,numpy as np
raw=pickle.load(open('../.working-loom/obs.pkl','rb'))
v,f=raw['3104 Controller and connectors'];m=tr.Trimesh(v,f,process=False)
cm=tr.collision.CollisionManager();cm.add_object('m',m)
for y in [151.27,156.27]:
 lo=0;hi=1
 for j in range(16):
  t=.5*(lo+hi)
  a=tr.creation.box([.46,2*(2.05+t),2.92]);a.apply_translation([-168.927,y,-532.2])
  if cm.in_collision_single(a):hi=t
  else:lo=t
 print(y,lo)
