import trimesh as tr, numpy as np,sys
b=tr.load(sys.argv[1]); m=tr.collision.CollisionManager();m.add_object('front',b)
for i in range(4):
 t=tr.load('../w%d.stl'%i)
 d=[]
 for y in np.arange(0,49,.5):
  x=tr.transformations.translation_matrix((0,y,0))
  if m.in_collision_single(t,transform=x):d.append(y)
 print(i,'hits',d[:6],len(d),flush=True)
