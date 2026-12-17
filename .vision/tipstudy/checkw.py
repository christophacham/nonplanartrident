from show74 import *
from fit import *
for k in ['33','34']:
 a,b,c=cmap({k:fan[k]}).min_distance_single(assembly['74-01 Front clamp'],return_name=True,return_data=True)
 print(a,b,c.point(k))
print('render',flush=True)
for i,(o,t,f) in enumerate([([-91,60,-48],[0,-28,11],74),([88,65,-48],[0,-28,11],74),([75,76,-33],[0,-27,11],79)]):
 m=exploded()
 im,proj=show(m,np.array(o)+t,np.array(t),f,942,485)
 im.save(f'exp{i}.jpg',quality=94)
 for k in ['M2x8 socket L','M2x8 socket R','M2 hex nut R','M2 hex nut L','74-01 Front clamp','74-02 Camera cradle','EZON Optical glass']:
  print(i,k,proj(m[k].bounds.mean(0)).round(1))
