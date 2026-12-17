from reach import *
for t in [0,10,15,20,25,25.5,30,32.45,35,40,70]:
 s=np.array([np.concatenate(pose(t,d)[2:]) for d in np.arange(0,360,.25)])
 print(t,np.round([np.abs(s[:,:3]).max(),np.ptp(s[:,:3],axis=1).max(),s[:,3:].min(),s[:,3:].max()],3))
