from design import *
cms=[]
for i in range(4):
 w=tr.load(ref/f'../w{i}.stl')
 cm=tr.collision.CollisionManager();cm.add_object(str(i),w);cms.append(cm)
m=tr.load('new.stl')
fc=tr.collision.CollisionManager();fc.add_object('skirt',m)
for j,(l,r,y) in enumerate(sites):
 for d in ([-3.5,-4.,-4.25,-4.5,-4.75] if j==0 else [-3.7,-4.0,-4.25,-4.5,-4.8,-5.]):
  t=tie((l,r,y),0 if not j else d,d if not j else 8.6)
  print(j,d,[round(c.min_distance_single(t),3) for c in cms],round(fc.min_distance_single(t),3),flush=True)
