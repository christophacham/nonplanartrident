from study import *
print('ha',ha, 'hf',hf.shape, 'cf',cf)
for x in [hf,cf if np.ndim(cf)==2 else np.array([cf,cb])]:
 print(x[(x[:,2]<-155)&(x[:,2]>-240)][::4])
from imx import cq,tess
for name in ['h0','h1','h9']:
 m=cq.Shape.importBrep('../.work-head-select/cache/'+name+'.brep')
 v,f=tess(m)
 print(name,bounds(v))
 for height in [-175,-190,-205,-220,-235]:
  p=v[abs(v[:,2]-height)<6]
  if len(p):print(height,bounds(p))
