from export import *
parts=models()
for k,m in parts.items():
 if '0031' in k or '2727' in k:
  print(k,m.bounds,flush=True)
  for fn in [ref/'rimlive.stl','live.stl']:
   front=tr.load(fn);c=tr.collision.CollisionManager();c.add_object('skirt',front)
   print(fn,c.min_distance_single(m),flush=True)
   if m.is_volume:
    try:print('mesh overlap',m.intersection(front).volume,flush=True)
    except Exception as e:print(str(e)[:100])
for j in range(2):
 m=tr.load('demo%d.stl'%j);c=tr.collision.CollisionManager();c.add_object('tie',m)
 print('gap between ties',c.min_distance_single(tr.load('demo%d.stl'%(1-j))))
for x in (-147,-86,86,147):
 for high,r in [(-523,2.95),(-518,1.55)]:
  p=tr.creation.cylinder(radius=r,segment=[[x,0,-591],[x,0,high]])
  c=tr.collision.CollisionManager();c.add_object('f',tr.load('live.stl'))
  print('driver access',x,high,c.in_collision_single(p));assert not c.in_collision_single(p)
