from geom import *
obs=pickle.load(open('../.working-loom/obs.pkl','rb'))
for k,(v,f) in obs.items():
 lo=v.min(0);hi=v.max(0)
 if hi[2]<-557 or lo[2]>-500:continue
 if (lo[0]<-355 or hi[0]>-36 or hi[1]>353) and np.linalg.norm(hi-lo)>35:print(k[:34],np.r_[lo,hi].round(1))
