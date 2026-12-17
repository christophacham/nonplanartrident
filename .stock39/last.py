from scene39 import *
f,m,d=bodies()
for h in [11,5.5,0]:
 s=springpieces(h)[2][2]
 fixed=S.cm({**meshgroup(f),**{n:mesh(v).apply_translation(slide(h))for n,v,c in m}})
 g=mesh(s,.02)
 print(h,g.bounds.ravel().round(2),fixed.min_distance_single(g,return_name=True),fixed.in_collision_single(g,return_names=True),flush=True)
 assert not fixed.in_collision_single(g)
g=cq.importers.importStep(str(out/(name39+'.step'))).val().Solids()
u=orient39(cap())
k=min(g,key=lambda s:abs(s.Volume()-u.Volume()))
print('stock upper plate',u.Volume(),k.Volume(),bounds(k),bounds(u),flush=True)
print('original comparison',u.cut(k).Volume(),k.cut(u).Volume(),flush=True)
