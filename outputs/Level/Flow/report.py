from metrics import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import Normalize,LinearSegmentedColormap
import csv
R=table('base',False);S=table('moderate',False)
assert R.shape[0]==12 and S.shape[0]==12
I=[info(Path('base/%02d'%j)) for j in range(1,13)]
Q=R[:,5]; V=R[:,6];H=R[:,2]
A=np.array([i[3] for i in I])
print('total L/s',Q.sum(),'flow spread',Q.std()/Q.mean(),'range relative to max',1-Q.min()/Q.max(),'min max',1+np.argmin(Q),1+np.argmax(Q))
print('mean speed',V.mean(),'speed range',V.min(),V.max(),'max imbalance %',abs(R[:,7]).max(),'max drift %',abs(R[:,9]).max())
print('mesh change',abs(Q/S[:,5]-1).max(),'angle range',A[:,1].min(),A[:,1].max(),'flow shares %',Q/Q.sum()*100)
print('planar left-right normalized sum', (Q+Q[::-1])/(Q.mean()*2))
with open('Slots.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Slot on left front to back','Slot on right front to back','Entry mm2','Exit mm2','Flow L_per_s','Share pct','Mean normal speed m_per_s','Up angle deg at boundary','Net flow imbalance pct','Flow drift over saved steps pct','Coarser L_per_s','Finer vs coarser pct'])
 for j,row in enumerate(R):
  w.writerow([j+1,12-j,*np.round([H[j],row[3],Q[j],Q[j]/Q.sum()*100,V[j],A[j,1],row[7],row[9],S[j,5],100*(Q[j]/S[j,5]-1)],5)])
def cent(p,ax):
 return (np.take(p,range(p.shape[ax]-1),axis=ax)+np.take(p,range(1,p.shape[ax]),axis=ax))/2
def plot():
 navy='#112c41';teal='#00766e';grey='#506674';paper='#f6f9fa';yellow='#ef9623'
 fig=plt.figure(figsize=(14,9),facecolor=paper)
 def label(x,y,s,sz=12,c=navy,w='normal',ha='left'):
  fig.text(x,y,s,size=sz,color=c,va='center',ha=ha,weight=w)
 label(.044,.954,'Where the air goes inside V31',24,navy,'bold')
 label(.951,.955,'TRIDENT 250    /    LEFT DUCT',12,teal,'bold','right')
 label(.044,.909,'12 independent passages   •   60 Pa total inlet pressure assumed at each entry   •   Free discharge to ambient',13,grey)
 cm=LinearSegmentedColormap.from_list('air',['#163457','#126590','#18a2ad','#a3dca8','#ffdb6c','#ea8040','#b7362c'])
 nm=Normalize(0,14)
 def panel(rect):
  ax=fig.add_axes(rect);ax.axis('off');ax.set_aspect('equal')
  return ax
 def painter(ax,p,z):
  ax.pcolormesh(p[:,:,0],p[:,:,1],z,norm=nm,cmap=cm,shading='flat',edgecolors='none',rasterized=True)
 label(.044,.852,'01    Internal speed along the passages',14,teal,'bold')
 label(.721,.852,'02    Turn at slot 8',14,teal,'bold')
 ax=panel([.04,.425,.635,.392])
 for j,(p,v,_,ang) in enumerate(I):
  n=v.shape[1]//2
  # Follow mid-depth sheet before the turn
  z=p[:,n,2];end=np.where(z>=276)[0][0]
  u=cent(v,1)[:end,n-1,:,:]
  # match turning surface projection with slot labels
  painter(ax,p[:end+1,n,:,1:],np.linalg.norm(u,axis=-1))
  y=p[end,n,:,1].mean()
  ax.text(y,282.0,str(j+1),ha='center',va='center',color=navy,fontsize=11,fontweight='bold')
 ax.set_xlim(-116,116);ax.set_ylim(181,287)
 ax.annotate('Fan inlet',xy=(35,191),xytext=(35,182),fontsize=11,ha='center',va='center',fontweight='bold',color=navy,arrowprops={'arrowstyle':'-|>','color':navy})
 ax.text(-113,184,'Front of printer',ha='left',va='center',color=grey,fontsize=11)
 ax.text(113,184,'Rear',ha='right',va='center',color=grey,fontsize=11)
 ax=panel([.72,.461,.22,.352])
 p,v,_,ang=I[7];u=cent(v,2)[:,:,4];xx=p[:,:,5,::2]
 painter(ax,xx,np.linalg.norm(u,axis=-1))
 indices=np.arange(0,len(v)-1,10)
 xy=cent(cent(xx,0),1)[indices,8];vectors=u[indices,8,::2]
 ax.quiver(xy[:,0],xy[:,1],vectors[:,0],vectors[:,1],color='white',scale=1.25,scale_units='xy',angles='xy',width=.011,headlength=4.5)
 ax.set_xlim(-10,56);ax.set_ylim(190,300)
 ax.text(36,293,'Exit',ha='left',fontsize=11,color=navy,weight='bold')
 ax.text(10,186,'Inlet',ha='center',fontsize=11,color=navy,weight='bold')
 ca=fig.add_axes([.24,.401,.395,.012]);cb=fig.colorbar(mpl.cm.ScalarMappable(norm=nm,cmap=cm),cax=ca,orientation='horizontal')
 cb.outline.set_visible(False);cb.ax.tick_params(labelsize=9,length=2,colors=grey)
 label(.044,.404,'Internal speed (m/s)',12,navy,'bold')
 label(.044,.328,'03    Flow through each slot',14,teal,'bold')
 label(.947,.328,'Share of the total for one duct',11,grey,'normal','right')
 ax=fig.add_axes([.053,.125,.887,.159]);ax.set_facecolor(paper)
 a=100*Q/Q.sum()
 x=np.arange(1,13)
 bars=ax.bar(x,a,width=.70,color=[('#a34d26' if i==a.argmin() else '#13658a' if i==a.argmax() else '#188787') for i in range(12)])
 ax.bar_label(bars,labels=['%.1f%%'%val for val in a],fontsize=10,color=navy,padding=4)
 ax.set_xticks(x);ax.set_xlim(.43,12.57);ax.set_ylim(0,10.8);ax.set_yticks([]);ax.spines[:].set_visible(False);ax.tick_params(length=0,pad=6,colors=navy,labelsize=11)
 label(.044,.064,'Both prints are identical. Read the slot numbers in reverse for the right side of the printer.',12,navy,'bold')
 label(.044,.029,'Steady OpenFOAM model of the internal passages. Fan swirl, air outside the lip, print geometry and cooling performance are untested.',10.5,grey)
 fig.savefig('V31 airflow.png',dpi=145)
 fig.savefig('thumb.png',dpi=82)
plot()
