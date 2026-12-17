from frame import *
from scipy.ndimage import distance_transform_edt
d=fixed()
x,y=np.mgrid[-182:-63:1,286:380:1]
st=np.stack((x,y,x*0-405),axis=-1).reshape((-1,3))
M=tm.util.concatenate([m for k,m in d.items() if k.split('/')[0] in ['10','41','50'] and m.bounds[1,0]>=-182 and m.bounds[0,0]<=-63 and m.bounds[1,1]>286 and m.bounds[0,2]<-405 and m.bounds[1,2]>=-516])
print(M.bounds)
o=~M.ray.intersects_any(st,np.tile([0,0,-1],(len(st),1)))
r=distance_transform_edt(o.reshape(x.shape))
for j in range(5):
 idx=np.unravel_index(r.argmax(),r.shape)
 print(x[idx],y[idx],r[idx]);r[(x-x[idx])**2+(y-y[idx])**2<12**2]=0
