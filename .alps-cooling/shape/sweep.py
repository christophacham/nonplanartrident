from pathlib import Path
import sys
import numpy as np
import trimesh as tm
here=Path(__file__).resolve().parent
root=here.parent.parent
sys.path.insert(0,str(root/'.alps-lift'))
from check import cm,bvh,metric,combine,dist,dock,Group,black,pickle,get
def run(k):
 a=pickle.load(open(root/'.alps-mech/alps.pkl','rb'))
 h=get('head')[2:]
 m=tm.load(here/(k+'-wall.stl'))
 r=Group([('R',black,m),('L',black,m.copy().apply_scale([-1.,1.,1.]))])
 base=bvh(combine(r))
 def check(parts):
  obj=bvh(combine(parts))
  ds=np.array([dist(obj,base,[0,-y,0]) for y in np.arange(0,60.01,.25)])
  return np.min(ds),np.argmin(ds)*.25
 print(k,'angles w HC',metric(combine(r+a+h)),'clearance to old hardware',cm(r).in_collision_other(cm(h),return_names=True),flush=True)
 print(k,'core',check(a[:20]),'parts',check(a[20:]),flush=True)
 print(k,'min dock',check(dock()),flush=True)
if __name__=='__main__':
 for n in sys.argv[1:]:run(n)
