from conversion import *
for i,cs in [(2,middle+rear),(3,front)]:
 m=tr.load('cadpart%d.stl'%i)
 s=tr.collision.CollisionManager();s.add_object('solid',m)
 for x,y in cs:
  d=tr.creation.cylinder(radius=4,sections=64,segment=[[x,y,-509.01],[x,y,-554]])
  print(x,y,s.in_collision_single(d),flush=True)
  assert not s.in_collision_single(d)
