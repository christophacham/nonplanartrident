from pathlib import Path
import numpy as np,re,sys
from scipy.spatial import cKDTree
from scipy.ndimage import distance_transform_edt
def gcode(p):
 typ='';x=y=z=0
 a=[]
 for ln in open(p):
  if ln.startswith('; FEATURE:'):typ=ln[10:].strip()
  if ln.startswith('G1 '):
   d={a:float(b) for a,b in re.findall(r'([XYZE])(-?[.0-9]+)',ln.partition(';')[0])}
   x1,y1,z=d.get('X',x),d.get('Y',y),d.get('Z',z)
   if d.get('E',0)>0 and typ in ['Bridge','Support interface','Support','Support transition']:a.append([x,y,z,x1,y1,int(typ=='Bridge')])
   x,y=x1,y1
 return np.array(a)
if __name__=='__main__':
 for n in sys.argv[1:]:
  if not Path('verify'+n+'/plate_1.gcode').exists():continue
  a=gcode('slice'+n+'/plate_1.gcode');np.save(n+'actual.npy',a)
  b=a[a[:,5]==1];s=a[a[:,5]==0];print(n,len(a),len(s),np.round(np.percentile(np.linalg.norm(b[:,:2]-b[:,3:5],axis=1),[90,95,99,100]),1),flush=True)
