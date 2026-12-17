from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
from matplotlib import rcParams
rcParams['font.family']='DejaVu Sans'
fig=plt.figure(figsize=(13,6.6),facecolor='#f8f9fa')
fig.text(.045,.914,'Where the material goes',weight=680,fontsize=23,color='#17242e')
fig.text(.045,.854,'Front left arm  /  cross-section just under the level ball position  /  actual slicer paths',fontsize=12.5,color='#516170')
cm=LinearSegmentedColormap.from_list('wall',['#f8f9fa','#91a4ae','#425462','#18232a'])
for i,(name,n,m,t) in enumerate([('y_4_5_40','Compact reference','213.1 g','40% gyroid'),('V_P','Reinforced','206.4 g','0% sparse infill'),('V_L','Light','178.3 g','0% sparse infill')]):
 x=.04+i*.318
 ax=fig.add_axes([x,.207,.28,.566])
 mat=np.load(name+'0_mat.npy',mmap_mode='r')
 shape=mat[:,:,632:638].mean(axis=2)/255.
 ax.imshow(shape,extent=[-33,23,-31,-31+shape.shape[0]/5],aspect='equal',origin='lower',cmap=cm,vmin=0,vmax=.9)
 ax.set_xlim(-18.25,18.25);ax.set_ylim(-32,7);ax.axis('off')
 for pos in [-6.3,6.3]:
  ax.add_patch(plt.Circle((pos,-4.069398),1.5,lw=.85,edgecolor='#576877',fc='#bdc9d1'))
 ax.add_patch(plt.Rectangle((-5,-9.25),10,3,color='#3b8696',lw=.8))
 ax.add_patch(plt.Circle((0,0),6,ec='#b17027',fc='#e9b565',lw=.85))
 fig.text(x+.14,.148,n+'   '+m,ha='center',fontsize=13.6,weight='bold',color='#a82327' if i==1 else '#202d36')
 fig.text(x+.14,.098,t,ha='center',fontsize=11,color='#586975')
fig.text(.5,.025,'Mass includes the three black arms. Darker areas show more deposited ASA across a 1.2 mm slice. Hardware is shown for context.',ha='center',fontsize=10,color='#516170')
fig.savefig('kit/Material sections.png',dpi=125)
