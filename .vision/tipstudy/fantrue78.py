from head import *
from scipy.spatial import cKDTree
m=fixed['31_1'];print(m.bounds,flush=True)
for k in ['33','34']:
 g=fan[k];print(g.is_volume)
 ix=np.where(((g.vertices>m.bounds[0]-.005)&(g.vertices<m.bounds[1]+.005)).all(1))[0]
 print('in box',len(ix),g.vertices[ix].min(0),g.vertices[ix].max(0),flush=True)
 y=np.array([[-12.77,-16.25,31],[12.67,-16.25,31],[-11.4,-16.30,34],[11.4,-16.3,37]])
 print('in duct',g.contains(y),flush=True)
 xx=m.vertices
 w=xx[g.contains(xx)]
 if len(w):print('fan in duct',w.min(0),w.max(0),len(w),flush=True)
