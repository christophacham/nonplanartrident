import pickle,numpy as np,os
from pathlib import Path
from shapely.geometry import LineString
from scipy.spatial.transform import Rotation
for tag,i in [('10',686),('10',676),('41',22)]:
 m=next(x[4] for x in pickle.load(open('../../'+tag+'.pkl','rb')) if x[0]==i)
 axis=[0,0,1] if i==686 else ([1,0,0] if i==676 else [0,1,0])
 value=-9.4 if i==686 else (59 if i==676 else 405)
 coord=np.where(np.array(axis)==0)[0]
 for l in m.section(axis,np.array(axis)*value).discrete:
  l=l[:,coord]
  if i==22 or i==676:print(i,'sec',l.min(0).round(2),l.max(0).round(2))
  elif l[:,0].max()>50: print('guide',np.array(LineString(l).simplify(.22).coords)[:36].round(2).tolist())
 if i==686:
  for z in [-6,-12,-18,-22,-27]:
   print('z',z,[(l[:,:2].min(0).round(2).tolist(),l[:,:2].max(0).round(2).tolist()) for l in m.section(axis,np.array(axis)*z).discrete if l[:,0].max()>40])
