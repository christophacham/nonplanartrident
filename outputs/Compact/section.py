from parts import *
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
fig,axs=plt.subplots(6,2,figsize=(16,15),layout='constrained')
for g,k in enumerate([2,0]):
 s=old(k);m=asmesh(s)
 for j,(q,v) in enumerate([(1,-10),(1,0),(1,10),(2,22),(2,17.5),(2,10)]):
  ax=axs[j,g];d=np.eye(3)[q]
  seg=tm.intersections.mesh_plane(m,d,d*v)
  from matplotlib.collections import LineCollection
  ax.add_collection(LineCollection(seg[:,:,[0,3-q]],colors='#193956'))
  ax.set(xlim=(-103,8),ylim=((-23,47) if q==1 else (-26,26)),title=LABELS[k]+(' y=' if q==1 else ' z=')+str(v))
  ax.grid(alpha=.35);ax.set_aspect('equal'); ax.set_xticks(np.arange(-100,9,10))
fig.savefig('section.png',dpi=105)
