from scipy import ndimage as nd
import numpy as np,sys
from tracks import field
def report(tag,k):
 a=field(tag,k)>66
 low,high=-127,-33
 over=[]
 # estimate largest overlaid track area lacking a layer beneath
 for i in range(1,len(a)):
  act=a[i].copy()
  prev=a[i-1]
  if not act.any():continue
  loose=act & ~nd.binary_dilation(prev,iterations=2)
  if not loose.any():continue
  cand,n=nd.label(loose,np.ones((3,3)))
  items=nd.find_objects(cand)
  counts=np.bincount(cand.ravel())
  for j,sl in enumerate(items):
   if counts[j+1]<25:continue
   y,x=sl
   h,w=round((y.stop-y.start)*.2,1),round((x.stop-x.start)*.2,1)
   if min(h,w)<.7:continue
   y0,x0=max(y.start-100,0),max(x.start-100,0)
   s2=(slice(y0,y.stop+100),slice(x0,x.stop+100))
   rr=nd.distance_transform_edt(~prev[s2])
   rad=np.max(rr[cand[s2]==j+1])*.2
   over.append((round(float(rad),2),round(counts[j+1]*.04,2),round(x.start*.2-127,1),round(y.start*.2-33,1),round(i*.2-31,1),w,h))
 print(tag,k,'unsupported radius,area,x,y,z,w,h',flush=True)
 for item in sorted(over,reverse=True)[:9]:print(','.join(map(str,item)),flush=True)
if __name__=='__main__':
 for tag in sys.argv[1:]:
  for k in [0,2]:report(tag,k)
