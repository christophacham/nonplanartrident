from d17 import *
import shutil
from pm import bad
m=tm.load('clean17.stl')
v=cq.Shape.importBrep('flush.brep').Solids()[0]
def verify(m):
 print('check print',m.body_count,len(m.faces),m.is_volume,m.volume)
 assert m.is_volume and m.body_count==1 and bad(m)==0
verify(m)
p=m.vertices.copy();p[:,2]+=.64;r=np.hypot(*p[:,:2].T)-.75
print('cone',min(np.degrees(np.arctan2(p[:,2],r))),[min(p[:,2]-r*np.tan(np.radians(a))) for a in [20.15,26.63]])
m.vertices=m.vertices[:,[2,0,1]]
m.vertices-=m.bounds[0]
f=out/'DD17 - print face down.stl'
m.export(f)
verify(tm.load(f))
