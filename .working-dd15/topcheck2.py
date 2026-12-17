from upperinfo import *
for j in [0,1]:
 x=[-10.702,10.644][j];y=-17.203
 v=cq.Shape.importBrep('curve16.brep')
 def fast(r,lo,h):return cq.Solid.makeCylinder(r,h-lo,(x,y,lo))
 seat=fast(2.85,78.05,79.70)
 cyl=fast(1.5,72.05,78.05)
 for i in range(60):
  g=cq.Shape.importBrep('v15hw%d.brep'%i)
  a,b,c,d,e,f=box(g)
  if a<x+3 and b>x-3 and c<y+3 and d>y-3 and f>69 and e<128:
   print(j,i,box(g).round(3),'head gap',round(g.distance(seat),4),round(g.intersect(seat).Volume(),4),'tool above',round(fast(1.45,79.8,125).intersect(g).Volume(),2),flush=True)
 print('bore clearance',current(4).distance(cyl), 'inter',cyl.intersect(current(4)).Volume(), 'gap floor',cyl.distance(v))
