from chfit import *
import matplotlib.pyplot as plt
import matplotlib.collections as mc
def slice(parts,axis,levels,file,a1,a2):
 fig,ax=plt.subplots((len(levels)+1)//2,2,figsize=(11,4.3*((len(levels)+1)//2)))
 for a,h in zip(ax.flat,levels):
  d=np.eye(3)[axis]
  for m,col in parts:
   v=tm.intersections.mesh_plane(m,d,d*h)
   if len(v)>0:a.add_collection(mc.LineCollection(v[:,:,[a1,a2]],colors=col,linewidths=.95))
  a.autoscale_view();a.set_aspect('equal');a.grid(alpha=.25);a.set_title(str(h))
 fig.tight_layout();fig.savefig(file,dpi=97)
if __name__=='__main__':
 m=[(mesh(ch(i)),'#069c9c')for i in [96,97,88]]+[(mesh(cand(i)),col)for i,col in [(4,'#e53133'),(56,'#8236da'),(90,'#777777'),(101,'#273948'),(2,'#c78c10'),(8,'#c78c10')]]+[(mesh(hc(i,-3)),'#156fa7')for i in [18,5,13]]
 slice(m,0,[0,6,16.14,21.4],'slices.png',1,2)
 slice(m,2,[54,61,68,71],'slz.png',0,1)
