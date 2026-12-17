from scene39 import *
ff,mm,d=bodies()
for h in [11.,8.,5.5,3.,0.]:
 s=springpieces(h)[2][2]
 head39=S.cm({**meshgroup(ff),**{n:mesh(v).apply_translation(slide(h))for n,v,c in mm}})
 print(h,s.isValid(),bounds(s),head39.min_distance_single(mesh(s,.009),return_name=True),head39.in_collision_single(mesh(s,.009),return_names=True),flush=True)
 if h==13:
  n,g,c=mm[4];v=g.translate(tuple(slide(13)))
  print(n,bounds(v),s.intersect(v).Volume(),flush=True)
