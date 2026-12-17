from metrics import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import csv
old=np.loadtxt('V30 slots.csv',skiprows=1,delimiter=',')
new=np.loadtxt('Slots.csv',skiprows=1,delimiter=',')
with open('Pressure sweep.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Grid','Pressure Pa','Slot number','Volume L/s','Mean speed m/s','Flow weighted angle deg','Share pct'])
 for name,pa in [('low',30),('moderate',60),('base',60),('high',120)]:
  a=table(name,False)
  assert len(a)==12
  for j,t in enumerate(a):
   ang=info(Path(name)/('%02d'%(j+1)))[-1]
   w.writerow(['Fine' if name=='base' else 'Coarse',pa,j+1,*np.round([t[5],t[6],ang[1],100*t[5]/a[:,5].sum()],6)])
paper='#f5f8f9';dark='#122d40';grey='#475e6e';oldc='#ac552c';newc='#007974'
fig=plt.figure(figsize=(12,7.8),facecolor=paper)
def label(x,y,t,s=12,c=dark,w='normal',ha='left'):
 fig.text(x,y,t,ha=ha,va='center',weight=w,color=c,size=s)
label(.05,.94,'V31    /    Balanced cooling ducts',23,dark,'bold')
label(.05,.88,'Airflow per outlet, from front to rear on the left side',14,grey)
ax=fig.add_axes([.105,.576,.826,.248]);ax.set_facecolor(paper)
ax.spines[:].set_visible(False)
ax.set_xticks(range(1,13));ax.set_xlim(.8,12.2);ax.set_ylim(.73,1.01)
ax.set_yticks([.75,.80,.85,.90,.95,1.0]);ax.tick_params(length=0,pad=6,colors=grey);ax.set_ylabel('L/s',rotation=0,labelpad=17,color=grey)
ax.yaxis.grid(True,color='#dce5e9')
for q,c,name in [(old,oldc,'V30'),(new,newc,'V31')]:
 ax.plot(q[:,0],q[:,4],color=c,lw=2.5,marker='o',mec=paper,mew=1.2,ms=8)
 ax.text(12.25,q[-1,4],name,ha='left',va='center',fontsize=11,weight='bold',color=c)
label(.05,.472,'Exit geometry at the top bend',14,grey)
for x,q,c,tag in [(.05,old,oldc,'V30'),(.514,new,newc,'V31')]:
 ax=fig.add_axes([x,.151,.193,.27]);ax.set_aspect('equal');ax.axis('off')
 a=np.linspace(0,np.pi/2,80)
 v=tag=='V31';z=294.2+v*3.4;r=6+2*v;l=27.9-16.4*v
 X=np.r_[-6.5,17.5-24*np.cos(a),34,34,l+r-r*np.cos(a[::-1]),l]
 Z=np.r_[255,z-24+24*np.sin(a),z,z-7,z-7-r+r*np.sin(a[::-1]),255]
 ax.fill(X,Z,color=c,alpha=.18)
 ax.plot(X[:82],Z[:82],color=c,lw=2);ax.plot(X[82:],Z[82:],color=c,lw=2)
 theta=np.deg2rad(np.average(q[:,7],weights=q[:,4]))
 ax.plot([33,63],[z-3.5]*2,'--',lw=1,color=grey)
 ax.annotate('',xy=(63,z-3.5+29*np.tan(theta)),xytext=(34,z-3.5),arrowprops={'arrowstyle':'->','lw':2.3,'color':c})
 ax.set_xlim(-10,65);ax.set_ylim(252,303)
 label(x+.205,.399,tag,15,c,'bold')
 label(x+.205,.343,('Nearly level' if v else '6.4–7.2° upward'),13,dark,'bold')
 label(x+.205,.290,('14.5' if v else '0.1')+' mm straight exit',11.5)
 label(x+.205,.245,'%.1f%% slot imbalance'%((1-q[:,4].min()/q[:,4].max())*100),11.5)
 label(x+.205,.200,'%.2f L/s per housing'%q[:,4].sum(),11.5)
label(.05,.112,'Steady internal flow at 60 Pa assumed total inlet pressure. Imbalance = 1 − weakest flow / strongest flow.',11,grey)
label(.05,.065,'Arrows show direction at the opening. Air travel over the print and the real fan profile still need a physical test.',10.7,grey)
fig.savefig('V30 vs V31.png',dpi=160);fig.savefig('compare-small.png',dpi=82)
