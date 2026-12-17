from contact import *
cm=cmake()
for k in ['A','C','upper']:
 print(k)
 for s in [-1,1]:
  gg=read(home/('pass'+k));g=mirror(gg,s) if k!='upper' else gg
  m=mesh(g);print(s,bounds(g))
  for n in ['H35','H34','H50','H56','H4','H26','C0','H2','H6','H5','H8','Nebula','H30','H31']:
   w=tm.collision.CollisionManager();w.add_object(n,d[n])
   v,data=w.min_distance_single(m,return_data=True)
   if v<4: print(n,round(v,3),data.point(n).round(3))
  if k=='upper':break
