from align import *
for i in (0,1):
 q,p=components(i)
 dx=box(p)[:2].mean()
 for dj in (0,.001,.002,.005,.01,.015,.025,.05):
  v=q.translate((0,0,dj)).intersect(current(4))
  if v.Volume()<1e-7:
   print('good',dj);break
  print('Overlap',dj,v.Volume(),box(v))
 print('nominal seated insert → fastener path on duct axis',p.distance(cyl([-16.259,16.2][i],2.75,-29,2,71.052)))
 print('nominal seated insert → fastener path on carriage axis',p.distance(cyl([-16.13433,16.13524][i],2.75,-29,2,71.05747)))
 print('remaining clearance to bore r3',p.distance(cyl([-16.259,16.2][i],3.0,-29,2,71.052)))
 print('plastic left at bore', cq.Solid.makeCylinder(2.30,4.6,(dx,-17.203,70.462)).distance(cyl([-16.259,16.2][i],3.0,-29,2,71.052)))
