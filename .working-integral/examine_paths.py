import numpy as np
for tag in ('Foot','Bridge1'):
 q=np.load(tag+'seg.npy');a=q[q[:,5]==1]
 ds=np.linalg.norm(a[:,:2]-a[:,3:5],axis=1)
 print(tag,'pct99',np.percentile(ds,99),flush=True)
 print(np.c_[a[ds.argsort()[-7:],:5],np.sort(ds)[-7:]].round(2))
