from hardware import *
from scene import nearest
revised()
for (key,b,col,grp),o in hw():
 if grp!='Ties': continue
 v,f=b.tessellate(.07,.28)
 p=np.array([q.toTuple() for q in v])
 if p[:,2].min()>-475:continue
 t=min((nearest(x)[:2] for x in p))
 if t[0]<.13:print(key,t,flush=True)
