import numpy as np
from pathlib import Path
def ratings(v):
 s=v['s'];ax=v['ax']
 bend=abs(v['tilt'])*.038
 dev=abs(v['er'])+bend
 return np.array([s[1]-25,min(s[4:6])-.9,-22.35-s[2],.90-abs(s[0]-465),.40-dev.max(),-24.6-max(v['cp'][:,2])])
def choose(k):
 out=[]
 for file in Path('clips').glob(str(k)+'_[56789].npz'):
  a=dict(np.load(file));r=ratings(a)
  out.append((min(r),str(file),r,a))
 return max(out)
if __name__=='__main__':
 bad=[];s=[]
 for k in range(-1,121):
  if not Path('clips/%s_0.npz'%k).exists():continue
  value,file,r,v=choose(k);s.append(r)
  if value<0:
   bad.append(k);print(k,r.round(2).tolist())
 np.save('clips/bad.npy',bad)
 print('outliers',len(bad),'by criteria',np.sum(np.array(s)<0,0))
