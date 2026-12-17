from check import *
from stay import *
ns={}
exec((top/'.working-wire-motion/cache.py').read_text().split('import trimesh as tr,zipfile')[0],ns)
for i in [1089,1103,864,1166]:
 p=ns['mesh'](i);cm1=CollisionManager();cm1.add_object('F',tri(fork()))
 print(i,p.bounds,p.is_volume,flush=True)
 t=np.eye(4);d=[]
 for h in range(-110,91,5):
  t[2,3]=h;cm1.set_transform('F',t);d.append(cm1.min_distance_single(p))
 print(min(d),flush=True)
