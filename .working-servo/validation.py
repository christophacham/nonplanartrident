from inspectfit import *
import csv
from scipy.spatial.transform import Rotation
# Combined surfaces in world coordinates, test stationary unit under vertical load paths.
m=geos(0)
rows=[]
def dist(mgr,part,xyz):
 return round(mgr.min_distance_single(part,transform=T(-xyz)),4)
def measure(label,a,x,z,dy):
 p=home+[x,dy,0]
 lever.set_transform('lever',S.rot(a))
 shift=np.array([0,0,z])
 rows.append([label,round(z,3),round(a,3),round(dy,4),dist(lever,m[14],p-shift),dist(body,m[14],p-shift),dist(body,m[13],p-shift),dist(lever,m[0],p)])
for y in np.linspace(14,0,15):measure('Approach',0,0,13,y)
for z in np.linspace(13,0,27):measure('Deploy',0,0,z,0)
for a in np.arange(0,19.01,.25):
 lever.set_transform('lever',S.rot(a))
 lo,hi=0,14
 for _ in range(15):
  mid=(hi+lo)*.5
  if lever.in_collision_single(m[14],transform=T(-home-[0,mid,0])):hi=mid
  else:lo=mid
 measure('Contact',a,0,0,lo)
with open(out/'Cutter motion samples.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Phase','Pin lift from bottom mm','Lever rotation deg','Rearward motion from entry mm','Pin to lever gap mm','Pin to fixed head parts mm','Crosshead to fixed head parts mm','Mount to lever mm']);w.writerows(rows)
for l in ['Approach','Deploy','Contact']:
 r=[q[1:] for q in rows if q[0]==l];print(l,len(r),np.min(r,axis=0),np.max(r,axis=0))
