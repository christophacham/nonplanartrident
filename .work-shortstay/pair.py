from pathlib import Path
import matplotlib.pyplot as plt,os
p=Path(os.environ['XOUT'])/'Views'
fig=plt.figure(figsize=(12.2,4.6),facecolor='#edf3f5',dpi=120)
for j,(s,sub,n) in enumerate([('Short bed stay','44.5 mm   /   Direct to 2020','Stay2'),('Rear fork','2.5 mm tie   /   Recessed passage','Anchor2')]):
 x=.5*j;fig.text(x+.031,.909,s,fontsize=14,weight='bold',color='#183844');fig.text(x+.031,.852,sub,fontsize=10.7,color='#006c67')
 a=fig.add_axes([x+.007,.012,.486,.797]);a.imshow(plt.imread(p/(n+'.png')));a.set_axis_off()
fig.add_artist(plt.Line2D([.5,.5],[.05,.95],color='#c6d3d8',linewidth=.8))
fig.savefig(p/'Cable mounts.png')
