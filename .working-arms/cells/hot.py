import numpy as np
from matplotlib import pyplot as plt
from matplotlib.colors import LogNorm
import sys
name=sys.argv[1]
fig,axs=plt.subplots(3,2,figsize=(13,7))
for i in [0,1]:
 d=np.load('energy'+name+str(2*i)+'_1.9_1.5.npz')
 X=d['center'];mass=d['rho']*d['v']
 print(i,d['scores'])
 en=d['en']/d['scores'][:,None]
 for j in range(3):
  ax=axs[j,i]
  wi=((.35*en[0]+.65*en[1]) if j<2 else en[4])
  ai=2 if j==1 else 1
  a0=np.arange(-126,52,2);a1=np.arange(-32,22,2)
  def hist(w):
   return np.histogram2d(X[:,0],X[:,ai],bins=(a0,a1),weights=w)[0]
  m=hist(mass)
  ax.pcolormesh(a0,a1,np.ma.masked_where(m<0.25,hist(wi)/(m+.01)).T,cmap='inferno',norm=LogNorm(vmin=3.e-7,vmax=1.e-4))
  ax.set_aspect('equal')
  if i==0:ax.set_xlim(-100,50)
  for n in range(-120,41,20):
   if j==0:
    q=(X[:,0]>=n)&(X[:,0]<n+20)
    print(n,round(mass[q].sum()*.001,1),np.round(en[:,q].sum(axis=1)*100,1))
plt.tight_layout();fig.savefig('hot'+name+'.png')
