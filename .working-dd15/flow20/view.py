from results import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import patches
from matplotlib.colors import LinearSegmentedColormap,Normalize
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':'#162d3a','axes.edgecolor':'#abbec3','axes.labelcolor':'#415768','xtick.color':'#536879','ytick.color':'#536879'})
cm=LinearSegmentedColormap.from_list('speed',['#101e3b','#153a63','#166d8a','#18a4a7','#49c4ad','#bddf94','#fce28a','#f48b4e','#b9382b'])
def maps(tags,labels,out):
 fig=plt.figure(figsize=(13.7,6.75),dpi=135,facecolor='white')
 fig.text(.042,.94,'Part cooling around the nozzle',fontsize=20,weight='bold')
 fig.text(.958,.94,'DOWNDRAFT 4010   /   V20',fontsize=10,ha='right',weight='bold',color='#167d79')
 fig.text(.042,.887,'Air speed 0.55 mm above a flat print   •   Both blowers at 60 Pa   •   Front cover toward the bottom',fontsize=11.4,color='#506876')
 for j,(n,lab) in enumerate(zip(tags,labels)):
  c=Case(n)
  x0=.05+.312*j
  fig.text(x0,.817,lab,fontsize=13.2,weight='bold')
  r=c.ring()
  fig.text(x0,.776,'Mean %.2f m/s   •   Weakest %.2f m/s'%(r.mean(),r.min()),fontsize=10.6,color='#086e70')
  ax=fig.add_axes([x0,.203,.275,.558])
  g=np.linspace(-12,12,340);X,Y=np.meshgrid(g,g)
  vel=c.layer(X,Y)
  M=np.linalg.norm(vel,axis=-1)
  im=ax.imshow(M,cmap=cm,vmin=0,vmax=10,extent=(-12,12,-12,12),origin='lower',interpolation='bilinear')
  for rad in [2,4]:
   ax.add_patch(patches.Circle((0,0),rad,ec='white',ls='--',lw=1.35,fill=False))
  ax.add_patch(patches.Circle((0,0),.76,color='#142233',ec=None))
  ax.text(0,10.7,'REAR',fontsize=8,weight='bold',color='white',ha='center',va='center')
  ax.text(0,-10.7,'FRONT',fontsize=8,weight='bold',color='white',ha='center',va='center')
  for xx,yy,pr in hits(c):
   ax.plot(xx,yy,'x',ms=8,markeredgewidth=3.5,color='#132736')
   ax.plot(xx,yy,'x',ms=8,markeredgewidth=1.65,color='white')
  ax.set(xticks=[-12,-6,0,6,12],yticks=[-12,-6,0,6,12])
  ax.tick_params(axis='both',labelsize=8.4,pad=2,length=2)
  ax.set_xlim(-12,12);ax.set_ylim(-12,12)
  for spine in ax.spines.values():spine.set_visible(False)
 cax=fig.add_axes([.05,.10,.285,.022])
 bar=fig.colorbar(im,cax=cax,orientation='horizontal',ticks=np.arange(0,11,2));bar.outline.set_visible(False)
 cax.tick_params(labelsize=9,length=2)
 fig.text(.35,.102,'m/s',fontsize=10,weight='bold')
 fig.text(.427,.107,'Dashed rings bound the 2–4 mm sampling band. Crosses mark pressure peaks.',fontsize=9.6)
 fig.text(.427,.060,'Axes in mm   •   Static OpenFOAM estimates   •   Eight equal sectors per ring',fontsize=9.2,color='#506876')
 fig.savefig(out);plt.close(fig)
if __name__=='__main__':maps(['FB','FU','FH'],['Bambu as installed','Bambu raised 0.64 mm','HeatCore Air at standard height'],'Part cooling.png')
