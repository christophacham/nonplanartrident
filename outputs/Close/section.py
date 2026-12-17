from simple import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,Polygon
mpl.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none'})
navy='#152e44';gray='#50677b';teal='#007464';ice='#edf4f6';pale='#b3c9d4';line='#486276';gold='#ffc763';mag='#11a491';tangerine='#e15b2c'
fig=plt.figure(figsize=(14,8),facecolor='white')
def txt(x,y,s,size=14,col=navy,b=False,ha='left'):
 fig.text(x,y,s,weight='bold' if b else 'normal',color=col,size=size,ha=ha,va='center')
txt(.045,.937,'Trident 250  /  How the ball sits on the rods',23,b=True)
txt(.955,.934,'SECTION AT LEVEL    •    mm',11,gray,True,'right')
for i,(path,rpos,top,gap,caption) in enumerate([('../Simple/Parts/A0.step',5,-8.65,'2.65','Covered magnet'),('Parts/A0.step',HALF,ZMAG,'0.25','Exposed magnet')]):
 x0=.045+.473*i
 ax=fig.add_axes([x0,.223,.436,.525])
 ax.set_aspect('equal');ax.axis('off')
 ax.set_xlim(-11.55,11.55);ax.set_ylim(-13,2.9)
 ax.add_patch(Rectangle((-12,-15),24,19,facecolor=ice))
 a=cq.importers.importStep(path).val()
 sect=cq.Workplane('YZ').newObject([a]).section(0).val()
 for j,w in enumerate(sorted(sect.Wires(),key=lambda v:-v.Length())):
  pts=np.array([v.toTuple()[1:] for v in w.positions(np.linspace(0,1,5001))])
  ax.fill(*pts.T,color=ice if j else '#2b4661',edgecolor=navy,lw=1.)
 ax.add_patch(Rectangle((-5,top-3),10,3,facecolor=mag,edgecolor=teal,lw=1.1))
 ax.text(0,top-1.5,'80 × 10 × 3',ha='center',va='center',color='white',size=13,weight='bold')
 ax.add_patch(Circle((0,0),6,facecolor=pale,edgecolor=line,lw=1.2))
 ax.add_patch(Rectangle((-2.55,-2),5.10,6,facecolor=ice,edgecolor=line,lw=1.1))
 ax.add_patch(Rectangle((-2.5,-1.7),5,6,facecolor=gold,edgecolor='#975311',lw=.8))
 ax.text(0,-3.45,'Ø12',ha='center',va='center',size=13,color=navy,weight='bold')
 zr=-sqrt(7.5**2-rpos**2)
 for y in [-rpos,rpos]:
  ax.add_patch(Circle((y,zr),1.5,facecolor='#f9fbfc',edgecolor=line,lw=1.25))
  ax.text(y,zr,'Ø3',ha='center',va='center',size=11,color=navy,weight='bold')
  ax.plot([.8*y],[.8*zr],'o',color=tangerine,ms=5,markeredgecolor='white',mew=.7)
 ax.plot([0,0],[-6,top],lw=3,color=tangerine)
 for z in [-6,top]:ax.plot([-.45,.45],[z,z],lw=1.15,color=tangerine)
 if not i:ax.text(1,-7.85,'Plastic',color='white',size=10,va='center')
 else:
  for sign in [-1,1]:
   ax.annotate('Lip',xy=(sign*4.49,-5.9),xytext=(sign*8.4,-8.5),color='white',ha='center',va='center',size=11,arrowprops={'arrowstyle':'->','lw':1.1,'color':'white'})
 txt(x0,.835,'V2%d    %s'%(i+8,caption),17,navy,True)
 txt(x0,.785,'Rod centres %.1f mm apart'%(2*rpos),13,gray)
 txt(x0,.163,gap+' mm closest gap',16,teal if i else navy,True)
 txt(x0,.112,'The roof and air separate the ball from the bar.' if not i else 'Air only. The lips stop the bar rising further.',12,gray)
txt(.045,.045,'Orange dots mark the two rod contacts. The orange line marks the shortest distance to the magnet. Nominal CAD sizes.',11,gray)
fig.savefig('Magnet section.png',dpi=116)
fig.savefig('Magnet section.pdf')
