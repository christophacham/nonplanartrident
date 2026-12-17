from setup import *
import pickle,vtk
from scene import loc,names,lim
from collections import Counter
init('last')
def nearest(p):
 close=[0.,0.,0.];g=vtk.mutable(0);cell=vtk.mutable(0);d=vtk.mutable(0.0)
 if not loc.FindClosestPointWithinRadius(p,45.,close,cell,g,d):return 100.,'free',close
 return math.sqrt(float(d)),names[np.searchsorted(lim,int(cell),'right')],np.array(close)
dump={}
for k,o in R.items():
 p=o['path'];dump[k]=[]
 for q in p[[0,-1]]:
  d,n,t=nearest(q);dump[k].append([round(d,3),n,np.round(t,4).tolist()])
 if not k.startswith('H'):print(k, ' '.join(f'{d:.2f} {n[:13]}'for d,n,t in dump[k]))
Path('../.working-native/dist.json').write_text(json.dumps(dump,indent=2))
