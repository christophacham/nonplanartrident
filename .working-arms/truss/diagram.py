from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
fig=plt.figure(figsize=(12,7.7),facecolor='#f6f8fa')
ink='#1c2630'; accent='#cc252a'
fig.text(.055,.909,'How the internal truss developed',weight='bold',fontsize=24,color=ink)
fig.text(.055,.856,'Multi-load density optimization    /    24 iterations per mount    /    4 mm concept grid',fontsize=12,color='#4c6071')
pal=LinearSegmentedColormap.from_list('density',['#ecf0f3','#c4d0da','#758799','#344551','#151a24'])
weights=[.20,.38,.16,.26]
for i,desc in enumerate(['Front pair','Rear return']):
 d=np.load('topology'+str(i)+'.npz')
 x,y,z=d['centers'].T;rho=d['iteration'][-1]
 bins=[np.arange(-126,52,4),np.arange(-31,16,4)]
 f=lambda a:np.histogram2d(x,z,bins=bins,weights=a)[0]
 den=f(rho)/np.maximum(1,f(np.ones_like(rho)))
 ax=fig.add_axes([.05,.527-i*.255,.60,.193])
 ax.pcolormesh(*bins,np.ma.masked_where(f(rho)==0,den).T,cmap=pal,vmin=0,vmax=1)
 ax.set_aspect('equal');ax.set_facecolor('#f6f8fa');ax.axis('off')
 fig.text(.055,.741-i*.255,desc,fontsize=13,color=ink,weight='bold')
 ax=fig.add_axes([.703,.545-i*.255,.232,.158])
 vals=d['ratios']@weights
 ax.plot(np.arange(1,25),vals,color=accent,lw=2.5)
 ax.scatter([24],[vals[-1]],color=accent,zorder=4,s=28)
 ax.set_xlim(1,25);ax.set_ylim(.30,1.08);ax.set_facecolor('#f6f8fa')
 ax.set_xticks([1,8,16,24]);ax.set_yticks([.4,.7,1]);ax.tick_params(colors='#586b7c',labelsize=9,length=0)
 ax.spines[:].set_visible(False);ax.grid(axis='y',color='#d1d9e2')
 fig.text(.697,.741-i*.255,'Relative compliance',fontsize=12,color=ink,weight='bold')
 fig.text(.88,.62-i*.255,f'{vals[-1]:.3f}',fontsize=12,color=accent,weight='bold')
fig.text(.055,.181,'Darker areas mark the material retained by the solver, averaged across the width of each arm.',fontsize=11,color=ink)
fig.text(.055,.133,'The denser shoulders and thin side paths guided the printable ribs. The graphs compare each optimization step',fontsize=11,color='#516373')
fig.text(.055,.102,'with its own initial material distribution. They do not predict the improvement of the printed part.',fontsize=11,color='#516373')
fig.savefig('kitM/Topology.png',dpi=130)
