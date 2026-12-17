exec(open('installed.py').read().split('for (name,s')[0])
obj0=tr.load(Path.home()/'Downloads/R2 harness TU1 verified.stl');print('Onshape TU1',obj0.bounds,'local',obj(next(pi_straps())[0][1]).bounds);assert np.allclose(obj0.bounds,obj(next(pi_straps())[0][1]).bounds,atol=.003)
targets=[m for m in usb if m.bounds[0,0]<-270]
for m in targets:print(m.bounds.round(1).flatten(),flush=True)
for dx in [0]:
 t=obj0.copy();t.apply_translation([dx,0,0])
 cm=CollisionManager();cm.add_object('belt',t)
 print(dx,[(round(cm.min_distance_single(u),4),cm.in_collision_single(u))for u in targets],cm.min_distance_single(front),flush=True)
