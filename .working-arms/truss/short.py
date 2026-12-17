import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import distance_transform_edt
fig,ax=plt.subplots(3,2,figsize=(11,8))
for n,k in enumerate([0,2]):
 m=np.load('K_pkg%d_mat.npy'%k,mmap_mode='r')
 for i,j in enumerate([80,82,84]):
  old,cur=m[j-1:j+1]>60
  d=distance_transform_edt(~old)*.2
  grid=np.where(cur,1.,0.)
  grid[cur&(d>.31)]=4.
  print(n,j,d[cur].max())
  ax[i,n].imshow(grid,origin='lower',extent=(-127,51,-38,26),vmin=0,vmax=4,cmap='viridis')
  ax[i,n].set_xlim(-127 if n else -103,-75 if n else -51)
  ax[i,n].set_ylim(-37 if n else -8,-12 if n else 22)
fig.tight_layout();fig.savefig('flag.png')
