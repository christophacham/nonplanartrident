from check78 import *
from release78 import stepcheck
for code in ['CPAP','4010']:
 m=head(code);fan=m.pop('31_1');m.pop('31_0')
 cm=CollisionManager()
 for k,v in m.items():cm.add_object(k,v)
 for u in np.arange(0,8,.1):
  hit,names=cm.in_collision_single(fan,tm.transformations.translation_matrix([0,u,0]),return_names=True)
  if hit:print('aft fan interference',code,round(u,2),names);break
 else:print(code,'no backing stop')
# Camera centreline
reg=geo()
o=tm.util.concatenate(list(reg.values()))
for code in ['CPAP','4010']:
 sc=scene(head(code)|{'kit':o}|lead)
 p=P-D*.05
 A=np.vstack([-D,p*0+[0.,0.,-.6398]-p])
 t,k=shoot(sc,np.tile(p,(2,1)),A)
 print('optical check',code,t,k)
print('ray bed',P-D*((P[2]+.8398)/D[2]))
