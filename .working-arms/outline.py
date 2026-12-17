import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Circle
import trimesh as tr, numpy as np
fig,axs=plt.subplots(2,1,figsize=(12,7))
for k,ax in zip([0,2],axs):
 m=tr.load('m'+str(k)+'.stl')
 for h,color in [(1.9,'black'),(-17,'orange'),(-30,'r')]:
  for i in m.section(plane_origin=[0,0,h],plane_normal=[0,0,1]).discrete:ax.plot(*i[:,:2].T,color=color,lw=.8)
 ax.set_aspect('equal');ax.grid(ls=':',alpha=.8)
 ax.set_xticks(np.arange(-125,50,10));ax.set_yticks(np.arange(-30,16,5))
plt.tight_layout();fig.savefig('walls.png')
