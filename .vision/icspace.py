from bounds import *
for i,n,c,b,m in load('.working-dd15/hw/10'):
 l,h=m.bounds
 if min(h-[-160,285,-330])>0 and min(np.array([-5,400,-207])-l)>0:
  print(i,n[-20:],bounds(m.vertices))
