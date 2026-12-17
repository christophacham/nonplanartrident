from scan import *
from itertools import product
from scipy.spatial import ConvexHull
def corners(b):return np.where(np.array(list(product([0,1],repeat=3))),b[:3],b[3:])
a=np.load('bounds.npy')
if __name__=='__main__':
 R=[];B=[];DZ=[]
 for t,d in a[:,:2]:
  r,b,dz=pose(t,d)
  R.append(r);B.append(b);DZ.append(dz)
 R=np.array(R);B=np.array(B);DZ=np.array(DZ)
 np.savez('grid.npz',R=R,B=B,DZ=DZ,ang=a[:,:4])
 allcorn=np.vstack([corners(bounds(v))for v,f in lift[:16]])
 z=R@allcorn.T+B[:,:,None]
 lo=z.min(axis=2);hi=z.max(axis=2)
 lo[:,2]+=a[:,2];hi[:,2]+=a[:,3]
 np.savez('boxes.npz',lo=lo,hi=hi)
 print('envelope',lo.min(axis=0),hi.max(axis=0),flush=True)
 hz=R[:,:,2];d1=hz*(B+[0,0,0]);level=(d1.sum(axis=1)-294.29994)/hz[:,2]+a[:,3]
 found=[]
 for i,(v,f) in fixed.items():
  b=bounds(v)
  test=((lo<=b[3:])&(hi>=b[:3])).all(axis=1)
  if not test.any():continue
  s0=np.flatnonzero(test)
  bound=(np.where(hz[s0]>0,b[:3],b[3:])*hz[s0]).sum(axis=1)/hz[s0,2]-level[s0]
  if bound.min()<2:
   bad=s0[bound<2];found.append(i)
   print(i,title(i),len(s0),len(bad),round(bound.min(),2),b.round().astype(int).tolist(),flush=True)
 print('critical',len(found))
