from info import *
from pathlib import Path
print('read')
for j in ['N','W','X','S','R']:
 f='mark'+j+'.stl'
 m=tm.load(home/f)
 v=m.vertices
 print(j,m.is_volume,round(m.volume,3),round(np.degrees(np.arctan2(v[:,2]+.64,np.linalg.norm(v[:,:2],axis=1)-.75)).min(),2),len(m.faces))
