from upperinfo import *
v=cq.Shape.importBrep('curve16.brep')
def std(i):return cq.Shape.importBrep(f'default{i}.brep')
for i in (0,1):
 s=2*i-1
 for typ,sh,c,duct,m,br in [('V4',std([38,36][i]),ref(37),ref([39,41][i]),ref(42),ref(10)),('V16',current([5,8][i]),v,mk(36+i),current(4),current(26))]:
  a=box(sh)
  x,z1=a[:2].mean(),a[4:].mean()
  q=cyl(x,2.75,-35,-.401,z1)
  print(typ,s,'center',x,z1, 'z minmax',a[2:4],'axial cover gap',sh.distance(c), 'through path',q.distance(c),'mount',sh.distance(m),'carriage',sh.distance(br),'interference',sh.intersect(br).Volume(),flush=True)
  if typ=='V4':
   print('duct',sh.intersect(duct).Volume(),q.distance(duct))
  else:
   sc=M(mesh(sh,.002));dt=M(duct);part=sc^dt
   print('duct',part.volume(),part.bounding_box())
  x2=s*16.135+.0005
  csh=sh.translate((x2-x,0,71.057-z1))
  cm=tm.collision.CollisionManager();cm.add_object('duct',duct if typ=='V16' else mesh(duct))
  print('insert aligned',q.translate((x2-x,0,71.057-z1)).distance(c),csh.distance(m),csh.distance(br),round(cm.min_distance_single(mesh(q.translate((x2-x,0,71.057-z1)))),3),flush=True)
