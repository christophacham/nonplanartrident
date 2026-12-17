import numpy as np
from scipy.interpolate import CubicSpline
from scipy.ndimage import maximum_filter
p=np.load('../.working-bed-electrical/pack.npy')
r=np.array([1.22,1.15,1.15,.6,.6])
seq=CubicSpline(np.arange(11),p)(np.linspace(0,10,101))
a=np.arange(-3.6,3.61,.1);x=np.stack(np.meshgrid(a,a),axis=-1)
for R in [.5,.45,.4]:
 for s in [1,2,3]:
  good=np.ones(x.shape[:2],bool)
  for i,q in enumerate(seq[::s]):
   c=np.minimum((np.linalg.norm(x[:,:,None]-q,axis=-1)-r).min(2),3.95-np.linalg.norm(x,axis=-1))
   good=(c>R+.07) & maximum_filter(good,size=7)
   if not good.any():break
  print(R,s,i*s,good.sum(),x[good][::max(1,good.sum()//3)].round(1))
