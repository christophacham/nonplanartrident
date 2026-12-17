from fit import *
from shapely import LineString
def tops(s):
 f=toglass(s)
 for x in [0.12,42.3,66.8,70.3,72.15,72.5]:
  a=f.section([1,0,0],[x,0,0])
  print('x',x)
  for v in a.discrete:
   t=np.array(LineString(v[:,1:]).simplify(.0015).coords)
   if min(np.linalg.norm(t,axis=1))>5:continue
   print(np.round(t[(t[:,0]>-14)&(t[:,1]>-16)],4).tolist())
if __name__=="__main__":tops(S)
