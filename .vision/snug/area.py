from base import *
sc=tri(duct[1][1],duct[1][2])
for a in [(32,360,-203,-132,3,3.4),(21,362,-203,-134,3,3.4),(21,362,-203,-134,3,4.35)]:
 p,r,l=project(*eye(*a));x,y=np.meshgrid(np.linspace(-1,1,960),np.linspace(-1,1,540));vec=np.c_[x.ravel()*l[0],y.ravel()*l[1],np.ones(x.size)]@r
 o=np.broadcast_to(p,vec.shape);d=cast(sc,o,vec)['tfar']
 print(a,'cooler',np.mean(d<160),'pixels per mm',960/l[0]/np.linalg.norm(p-[-195,155.8,-205.45]))
