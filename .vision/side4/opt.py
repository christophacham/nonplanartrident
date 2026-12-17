from base import *
from itertools import product
cs=[]
for x,y,z in product([28,32,36,43,60],range(260,361,5),[-184,-188,-191,-194,-197,-200]):
 a=-90-np.degrees(np.arctan2(y-155.8,195+x));cs.append((x,y,z,a))
P=np.array([c[:3]for c in cs],float)
masks=[]
for xy in poses:
 ds=np.r_[xy-[125,122.451],0];q=np.array([-195.004,153.251,-205.65])+ds;valid=np.ones(len(P),bool)
 for k,b in [('fixed',0),('kit',0),('beam',[0,ds[1],0]),('head',ds)]:
  valid&=cast(ray.static[k],P-b,q-P)['tfar']>.99999
 masks.append(valid)
masks=np.array(masks)
for i,(x,y,z,a)in enumerate(cs):
 q,r,l=project(*eye(x,y,z,a,4,3.4));pt=(np.c_[poses+[-320,30.8],np.full(len(poses),-205.65)]-q)@r.T
 m=masks[:,i]&np.all(abs(pt[:,:2])<pt[:,2:]*l,1)
 print(x,y,z,round(a,1),sum(masks[:,i]),sum(m),int(m[np.all(poses==[125,125],1)][0]))
