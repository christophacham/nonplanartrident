import glob
from PIL import Image
import numpy as np
for file,pts in [('775d*',[(144,561),(716,561),(430,106),(234,525),(627,525),(430,189)]),('eb375*',[(110,595),(722,595),(416,94),(195,562),(637,562),(416,171)])]:
 a=np.array(Image.open(glob.glob('/tmp/codex-clipboard-'+file)[0]))[:,:,:3].astype(float)
 y,x=np.where((np.min(a,axis=2)>169)&(np.ptp(a,axis=2)<32));print(file)
 for xx,yy in pts:
  r=np.hypot(x-xx,y-yy);mask=r<42
  print(xx,yy,'white by radii',np.histogram(r[mask],bins=[0,3,6,9,12,15,18,21,24,27,30,33,36,39,42])[0])
  if yy in [561,595,106,94]:
   t=(r<11.9)&(r>8)
   xx1,yy1,d=np.linalg.lstsq(np.c_[2*x[t],2*y[t],np.ones(t.sum())],x[t]**2+y[t]**2,rcond=None)[0];print('centre',xx1,yy1,(d+xx1**2+yy1**2)**.5)
