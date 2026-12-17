from make import *
import trimesh as tr
live=tr.load(Path.home()/'Downloads'/'51E Curved front - mesh option - R2 curved front - integral mesh and Pi ties.stl')
live.apply_translation([195,0,0])
print(live.is_volume,live.euler_number,live.volume,live.body_count,live.bounds,flush=True)
assert live.is_volume and live.euler_number==-348 and live.body_count==1
exec("def rays(m):"+Path("check.py").read_text().split('def rays(m):')[1].split('assert rays(o)')[0])
assert rays(live)==0
l=tm.load('through.stl')
for m1,m2 in ((live,l),(l,live)):
 samples=tm.sample.sample_surface(m1,24000,seed=77)[0]
 dist=tm.proximity.closest_point(m2,samples)[1]
 k=dist.argmax();print(np.percentile(dist,[50,95,99,100]),samples[k],flush=True)
print('vol delta',live.volume-l.volume)
c=tm.collision.CollisionManager();c.add_object('front',live)
for n in ('leftshell','rightshell','leftpad','rightpad'):
 t=tm.load('../.working-fascia/build/'+n+'.stl')
 print(n,c.min_distance_single(t),flush=True);assert not c.in_collision_single(t)
for j in range(2):
 t=tr.load('../.working-pi-ties/demo%d.stl'%j);print('tie',j,c.min_distance_single(t));assert not c.in_collision_single(t)
for j in range(4):
 t=tr.load('../.working-fascia/w%d.stl'%j);print('USB',j,c.min_distance_single(t));assert not c.in_collision_single(t)
for x in [-147,-86,86,147]:
 for z,r in [(-523,2.95),(-518,1.55)]:
  d=tr.creation.cylinder(radius=r,segment=[[x,0,-591],[x,0,z]],sections=80)
  assert abs(live.intersection(d).volume)<0.00001
print('driver checks OK',flush=True)
live.export('cad.stl')
