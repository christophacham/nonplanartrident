from common import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
v=tm.load('volume.stl');v14=tm.load(root/'outputs/DownDraft14/Nonplanar 4010 cover.stl')
v14.vertices=v14.vertices[:,[1,2,0]]+[-30.52991772,-29.4058313,14.99917981]
def cuts(ms,pos,name,ax=1,xlim=(10,21),ylim=(14,24),cols=3,dpi=96):
 n=np.eye(3)[ax];indices=np.where(n==0)[0]
 fig,a=plt.subplots((len(pos)+cols-1)//cols,cols,figsize=(cols*5.15,4.15*((len(pos)+cols-1)//cols)),layout='constrained')
 for u,y in zip(a.flat,pos):
  for m,c in ms:
   l=tm.intersections.mesh_plane(m,n,n*y)
   u.add_collection(LineCollection(l[:,:,indices],colors=c,lw=1.1))
  u.set(xlim=xlim,ylim=ylim,aspect='equal',xticks=np.arange(np.ceil(xlim[0]),xlim[1]+.1,1 if np.ptp(xlim)<18 else 2),yticks=np.arange(np.ceil(ylim[0]),ylim[1]+.1,1),title=str(y));u.grid(alpha=.25)
 fig.savefig(name+'.png',dpi=dpi);plt.close(fig)
if __name__=='__main__':cuts([(v,'#c84918'),(mk(37),'#1459be'),(tm.load('g1.stl'),'#11a681'),(tm.load('g2.stl'),'#747474')],[-27.7,-23.2,-20.6,-17.15,-16.95,-16.5],'low16')
