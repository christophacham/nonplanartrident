from recess import *
from fit import toglass,M
s=pocket(3.8,-2.55,.45).cut(pocket(.60),pocket(-1.70,-3,1)).clean()
assert s.isValid() and len(s.Solids())==1
s.exportStl('test.stl',tolerance=.005,angularTolerance=.07,relative=False)
m=tm.load('test.stl');print(m.volume,m.extents,m.is_volume)
cm=tm.collision.CollisionManager();cm.add_object('ring',m)
for key in ('2727 Pi and display','0031 Pi and display','0034 Pi and display','0037 Pi and display'):
    t=toglass(M[key]);print(key,cm.min_distance_single(t));assert not cm.in_collision_single(t)
m.apply_translation([0,45.73,2.55]);m.export('kit/5 inch display - fit ring.stl')
a=tm.load('kit/5 inch display - fit ring.stl');assert a.is_volume and a.body_count==1
print(a.extents,a.volume, a.bounds)
