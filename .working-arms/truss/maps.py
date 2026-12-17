import matplotlib.pyplot as plt,numpy as np
fig,axs=plt.subplots(4,2,figsize=(13,9))
for i in [0,1]:
 d=np.load(f'topology{i}.npz');x,y,z=d['centers'].T
 rho=d['iteration'][-1]
 for j,(xx,yy,ok) in enumerate([(x,y,z<-23),(x,y,(z>-18)&(z<-3)),(x,y,z>=3),(x,z,np.abs(y)<=36)]):
  bins=[np.arange(-126,52,4),np.arange(-34,24,4) if j!=3 else np.arange(-31,16,4)]
  fun=lambda w:np.histogram2d(xx[ok],yy[ok],bins=bins,weights=w[ok])[0]
  a=fun(rho);b=fun(np.ones_like(x))
  ax=axs[j,i]
  ax.pcolormesh(*bins,np.ma.masked_where(b==0,a/np.maximum(1,b)).T,cmap='inferno',vmin=0,vmax=1)
  ax.set_aspect('equal')
plt.tight_layout();fig.savefig('maps.png')
