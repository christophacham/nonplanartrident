from check import scene,placed
import math,numpy as np
m={k:[] for k in ('fl','fr','rear','duct')}
for n,c,v,t in scene():
 if n in m:m[n].append(v)
P=[placed(0,0)]+[placed(a,h) for a in range(1,31) for h in range(360)]
R,O,H=map(np.stack,zip(*P))
w=np.array([0,0,-340.])
from geometry import pose,bflat
hh=np.stack([(pose(a,h)[2]-bflat)[:,2] for a in range(31) for h in range(1 if not a else 360)])
for k in m:m[k]=np.unique(np.vstack(m[k]),axis=0)
np.savez('frames.npz',R=R,O=O,hh=hh,**m)
