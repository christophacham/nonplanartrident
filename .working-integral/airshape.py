from info import *
import matplotlib as mpl
from matplotlib.patches import FancyArrowPatch
from examine import getParts
from matplotlib.collections import PolyCollection
def cross(a,m,C,alpha=1):
 p=m.vertices[m.faces][:,:,[1,2]]
 a.add_collection(PolyCollection(p,facecolor=C,alpha=alpha,edgecolor='none',antialiased=False,rasterized=True))
def trace(ax,p):
 a=np.array(p)
 ax.plot(a[:,0],a[:,1],color='#ffcb62',lw=1.3)
fig=plt.figure(figsize=(11.6,6.4),facecolor='#f3f5f7')
fig.text(.05,.91,'Full side profile',weight='bold',fontsize=22,color='#102b40')
fig.text(.05,.853,'Rear to the right   /   Shared 15 mm hose and inlet position   /   Inboard wall removed for the air path view',color='#405869',fontsize=11.2)
new=sys.argv[1]
for j,lab in enumerate(['V8    Fan pocket','V9    Integrated side','V9    Internal passage']):
 a=fig.add_axes([.025+j*.327,.078,.29,.70]);a.set_aspect('equal');a.set_xlim(-64,76);a.set_ylim(-3,187);a.axis('off')
 a.text(.5,1.025,lab,ha='center',transform=a.transAxes,weight='bold',fontsize=12.5,color='#143046')
 for k in ['H56','H26','Nebula','H4','H55','H54','C0','H50']:
  cross(a,d[k],('#b1bcc6' if k not in ('C0','H50') else '#d74646'))
 if not j:
  cross(a,d['duct34'],'#3f4a57')
  for k,(g,col,loc) in getParts('35','37').items():
   if 'fork' in k or k.startswith('Right') and 'riser' in k:cross(a,mesh(g),'#156d79')
   if k.startswith('Right') and 'band' in k:cross(a,mesh(g),'#e04e39')
  cross(a,tm.load('cfd/../' + str(home/'shellE.stl')),'#2b3440') if False else None
 else:
  for k in ['side'+new,'crown']:cross(a,tm.load(home/(k+'.stl')),'#156d79' if j==1 else '#354355')
 if j==2:
  for k in [new,'upper9']:cross(a,tm.load(home/'cfd'/(k+'.stl')),'#52cdbc')
 for y in (0,):a.axhline(-.64,color='#b9c6cd',lw=.74)
fig.text(.05,.034,'True-scale orthographic projections    •    Teal shows the replacement parts. Mint marks the air volume.',fontsize=10,color='#3f5869')
fig.savefig(home/('sides'+new+'.png'),dpi=150)
fig.savefig(home/'planlook.png',dpi=82)
