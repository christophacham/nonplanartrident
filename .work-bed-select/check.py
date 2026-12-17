from build import *
m=list(moving());items=m+housing
B={k:bb(g) for k,n,g,c in items}
for k,n,g,c in items:print('part',k,n,*B[k].ravel().round(3))
for i,(a,n,g,c) in enumerate(items):
 for b,j,h,e in items[:i]:
  if a in ['h24','h37','h100','h116','h140','h141','h170','h236'] and b[0]=='h':continue
  if a[0]==b[0] and a[0] in 'sh' and a not in ('s188','s189'):continue
  if not ((B[a][1]>B[b][0]+.0002)&(B[b][1]>B[a][0]+.0002)).all():continue
  # Surface proximity for long, fine wiring before doing a solid intersection
  if a[0]=='h' and a in ['h37','h100','h170','h24','h140','h116','h141','h236']:
   import trimesh as tm
   from verify import mesh
   if a not in globals().setdefault('manager',{}):
    w=tm.collision.CollisionManager();w.add_object(a,mesh(g));manager[a]=w
   if manager[a].min_distance_single(mesh(h))>.04:continue
  print('test',a,b)
  v=sum(u.Volume()for u in g.intersect(h).Solids())
  if v>1e-4:print('clash',a,n,b,j,round(v,4))
print('DONE')
