import sys,numpy as np
from pathlib import Path
sys.path.insert(0,'cfd')
from summary import case
from matplotlib import pyplot as plt
names=sys.argv[1:]
fig,ax=plt.subplots(2,len(names),figsize=(len(names)*3.1,5.1))
X,Y=np.meshgrid(np.linspace(-19,19,161),np.linspace(-19,19,161));Z=Y*0-.29
for i,n in enumerate(names):
 row,ui=case('cfd/'+n)
 for j in [0,1]:
  if not j:m=ui((X,Y,Z))
  else:m=ui((X,np.full_like(Y,-3.),Y))
  a=ax[j,i]
  a.imshow(np.linalg.norm(m,axis=-1),vmin=0,vmax=16,origin='lower',extent=(-19,19,-19,19),cmap='magma')
  if j:a.set_ylim(-1,17)
  else:
   a.set_title(n+'  '+str(round(row['ring'],1)))
   for r in [2,4]:a.add_patch(plt.Circle((0,0),r,fill=False,color='white',lw=.5))
  sl=np.s_[::11,::11];a.quiver(X[sl],Y[sl],m[:,:,0][sl],m[:,:,j+1][sl],color='#38ffdc',scale=175,alpha=.65)
plt.tight_layout();plt.savefig('map.png',dpi=90)
