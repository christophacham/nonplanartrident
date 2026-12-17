import numpy as np
grid=np.mgrid[0:251:5,0:251:5].reshape(2,-1).T
pts=np.c_[grid+[-320,30.8],np.full(len(grid),-205.7)]
for p in ([-103,366,-195],[-96,370,-195],[-90,365,-195],[-95,364,-195],[-90,361,-195],[-90,350,-195],[-363,12,-201],[-356,13,-201],[-353,14,-201],[-356,15,-201]):
 d=pts-p
 a=np.degrees(np.arctan2(d[:,0],d[:,1])) if p[1]<50 else np.degrees(np.arctan2(-d[:,0],-d[:,1]))
 q=np.linalg.norm(d,axis=1)
 print(p,'H sweep',np.round([a.min(),a.max(),a.mean(),(a.max()+a.min())/2,np.ptp(a)],1),'dist mm',np.percentile(q,[0,10,50,90,100]).round(1),'center',q[1300])
