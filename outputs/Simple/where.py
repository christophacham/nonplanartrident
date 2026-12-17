from test import *
for k,head,inds in [(0,70,slice(None,10)),(0,305,slice(11,None,2)),(2,0,slice(11,None,2)),(2,235,slice(None,10))]:
 r,o,z,s=poses(30,head);A=obj(arm(k)[:1]);p=obj(base()[inds]);setat(p,r,o-[0,0,z[k]])
 res=fcl.DistanceResult();q=fcl.distance(A,p,fcl.DistanceRequest(enable_nearest_points=True),res)
 print(k,head,q,res.nearest_points, (res.nearest_points[0][:2]-P[k])@DIR[k], flush=True)
