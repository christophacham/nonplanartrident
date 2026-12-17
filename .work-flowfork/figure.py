import matplotlib.pyplot as plt,os
from pathlib import Path
p=Path(os.environ['FF'])/'Views'
fig=plt.figure(figsize=(12.4,4.0),facecolor='#f2f5f6',dpi=122)
for idx,(version,case,dim) in enumerate([('PREVIOUS','Before','0.742 mm'),('REVISED','Revised','0.463 mm')]):
 x=.5*idx;col='#436175' if idx==0 else '#007e7b'
 fig.text(x+.028,.889,version+'   /   REAR FORK',color=col,size=12,weight='bold')
 ax=fig.add_axes([x+.007,.151,.486,.69]);ax.imshow(plt.imread(p/(case+' joint 2.png')));ax.set_axis_off()
 fig.text(x+.029,.065,'Maximum deflection at 100 N',size=11,color='#3d5465');fig.text(x+.47,.065,dim,size=14,weight='bold',color=col,ha='right')
fig.add_artist(plt.Line2D((.5,.5),(.065,.935),color='#ccd6df',linewidth=1.0))
fig.savefig(p/'Rear comparison.png')
