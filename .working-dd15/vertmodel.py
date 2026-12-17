from d16 import *
vc=cq.Shape.importBrep('curve16.brep')
def components(i):
 x=[-10.7025,10.6435][i];y=-17.2027
 s=current(19);b=box(s)
 # rotation -Y screw shank towards -Z
 q=s.translate((-b[:2].mean(),-(b[2]+6),-b[4:].mean())).rotate((0,0,0),(1,0,0),90).translate((x,y,78.2501))
 a=current(16);b=box(a)
 p=a.translate((-b[:2].mean(),-b[2],-b[4:].mean())).rotate((0,0,0),(1,0,0),-90).translate(([ -10.7027,10.6433][i],y,75.4618))
 return q,p
if __name__=='__main__':
 for i in [0,1]:
  q,p=components(i)
  print('dims',i,box(q).round(5),box(p).round(5),'fit',q.isValid(),p.isValid())
  for j in [4,34,44,50]:
   print('coll',j,q.intersect(current(j)).Volume(),q.distance(current(j)),p.distance(current(j)))
  print('cover',q.distance(vc),q.intersect(vc).Volume())
