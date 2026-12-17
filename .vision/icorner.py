from bounds import *
for i,n,c,b,m in load('.working-dd15/hw/10'):
 l,h=m.bounds
 if min(h-[-450,220,-180])>0 and min(np.array([-399.99,389,-20])-l)>0 and max(m.extents)<401:print(i,n[-16:],bounds(m.vertices))
