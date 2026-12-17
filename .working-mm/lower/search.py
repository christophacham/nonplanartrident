from opt import *
angles=np.c_[np.r_[0,np.repeat(np.arange(1,31),360)],np.r_[0,np.tile(np.arange(360),30)]]
def probe(x,y,ht):
 p=R@np.array([x,y,ht-283.4])+O
 side=-205.45-p[:,2]-3.65
 limits=65-H.max(1)-side
 corners=R@np.array([[-322,-68,-68,-322],[20.8,20.8,282.8,282.8],[-278.4]*4])+O[:,:,None]
 top=corners[:,2,:].max(1)+side
 sel=(p[:,1]<269.9)&(limits>1.3)&(side+H.min(1)>-64)
 if not np.any(sel):print(x,y,ht,'none',round(float(limits[(p[:,1]<270)].max()),2));return
 i=np.argmax(np.where(sel,limits,-1e3))
 l=np.argmin(np.where(sel,top,0.))
 print(x,y,ht, 'max stroke',round(float(limits[i]),2),angles[i].astype(int),'min crest',round(float(top[l]),2),angles[l].astype(int),round(p[l,1],1),round(limits[l],1))
if __name__=='__main__':
 for x in [-163.4,-157,-152,-147,-142]:
  for y in [294.5,300,306,312]:
   probe(x,y,1.75)
