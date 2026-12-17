from bounds import *
for i,n,c,b,m in load('.working-dd15/hw/10'):
 l,h=m.bounds
 for nm,a,b in [('R',[-9,399.9,-290],[10,425,-160]),('F',[-10,-45,-170],[10,-9.95,-49]),('E',[-400,-45,-300],[-380,-9.95,-175])]:
  if min(h-a)>0 and min(b-l)>0 and np.max(m.extents)<420:print(nm,i,n[-20:],bounds(m.vertices))
