from create import *
from r2 import config,pose,DIR,bflat,TH
from math import *
bs=np.load('frame.npy')
print('possible low interferences')
for i,a in enumerate(bs):
 if a[2]<-420 and a[5]>-500 and a[5]<-410:
  print(i, np.round(a,1))
p0=[cq.Shape.importBrep('lift%d.brep'%i) for i in range(16)]
tvals=np.array([v.toTuple() for p in p0 for v in p.Vertices()])
corners=np.array([[x,y,z] for x in [-322,-68] for y in [28.8,282.8] for z in [-302.9,-294.3]])
def values(t,d,h=0):
 r,b,dz=config(t,d,h)
 x,y=cos(radians(d)),sin(radians(d))
 xx=1-(1-cos(radians(t)))*x*x;yy=1-(1-cos(radians(t)))*y*y;xy=-(1-cos(radians(t)))*x*y
 u=atan2(((205*85/120)-120)*xy,120*xx+205*85/120*yy)
 drift=np.array([-120*(cos(u)*xy-sin(u)*yy),85*(cos(u)*(yy-xx)+2*sin(u)*xy),0])
 c=np.array([-195.,155.8,-340])
 delta=c+drift+[0,0,h]-r@c
 assert np.max(np.abs(delta-(b+[0,0,-340]+r@[0,0,340])))<1.e-5
 return r,delta,dz
if __name__=='__main__':
 entries=[]
 for tilt in range(31):
  for hd in range(0,360 if tilt else 1):
   r,b,dz=values(tilt,hd)
   low=max(-65,-110-dz.min());high=min(65.,90-dz.max())
   zlo=(r[2]@tvals.T+b[2]).min()
   zhi=(r[2]@tvals.T+b[2]).max()
   zplate=(r[2]@corners.T+b[2]).min()
   entries.append((tilt,hd,low,high,zlo+low,zhi+high,zplate+low))
 a=np.array(entries)
 for j in range(2,7):print(j,a[a[:,j].argmin()],a[a[:,j].argmax()])
 print(a[(a[:,0]==15)&(a[:,1]==330)])
 np.save('bounds',a)
