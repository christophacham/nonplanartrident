from geo import *
from opt import *
import csv
from pathlib import Path
from time import time
t=time()
def test(label,body,h):
 # First reject whole convex envelopes, use exact mesh where nearer than 3.5 mm
 orig=tm.util.concatenate([mesh(g) for g in body]); env=orig.convex_hull
 gap=np.full((len(R),3),200.)
 support=[]
 for j,n in enumerate(['fl','fr','rear']):
  vert=tm.util.concatenate(h[n]);arm=wrap(vert);envA=wrap(vert.convex_hull)
  rel=O.copy();rel[:,2]-=H[:,j]
  crit=[]
  hull=wrap(env);actual=wrap(orig)
  P=R@env.bounds.mean(0)+rel
  half=np.abs(R)@(env.extents/2)
  low=np.linalg.norm(np.maximum(np.maximum(vert.bounds[0]-P-half,P-half-vert.bounds[1]),0),axis=1)
  gap[:,j]=low
  for i in np.where(low<12.)[0]:
   trsf(hull,R[i],rel[i]);g=fcl.distance(hull,envA,fcl.DistanceRequest(),fcl.DistanceResult())
   if g<5:
    g=fcl.distance(hull,arm,fcl.DistanceRequest(),fcl.DistanceResult())
   if g<4.2:
    trsf(actual,R[i],rel[i]);g=fcl.distance(actual,arm,fcl.DistanceRequest(),fcl.DistanceResult());crit.append(i)
   gap[i,j]=g
  k=gap[:,j].argmin()
  print(label,n,'min',gap[k,j],'id',k,'at saved',gap[5371,j], 'refined',len(crit),time()-t,flush=True)
  if gap[k,j]<2.8:
   for ii,g in enumerate(body):
    ob=wrap(mesh(g));trsf(ob,R[k],rel[k]);z=dist(ob,arm)
    if z[0]<3.2:print('item',ii,z,flush=True)
 np.save(label+'.npy',gap)
if __name__=='__main__':
 h=pieces();test('forward413',unused(),h);test('lowMount',[g for n,g,c in assembly()],h)
