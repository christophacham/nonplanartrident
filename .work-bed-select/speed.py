from build import *
from route import *
from verify import mesh
from trimesh.collision import CollisionManager
import trimesh as tm
m=list(moving())
B={k:bb(g,True)for k,n,g,c in m}
def quick(k,g):
 if k in ('h133','h234'):return mesh(g)
 p=Path('cache/'+k+'.npz')
 if not p.exists():
  a=mesh(g);np.savez(p,v=np.float32(a.vertices),t=np.int32(a.faces));return a
 a=np.load(p);return tm.Trimesh(a['v'],a['t'],process=False)
for a,n,g,c in m[::-1]:
 if a not in ('h133','h234'):continue
 ca=CollisionManager();ca.add_object(a,quick(a,g));print('lead',a,g.Volume())
 for b,j,h,e in sorted(m,key=lambda t:t[0] in ('h24','h37','h100','h116','h140','h141','h170','h236')):
  if a==b or not ((B[a][1]>B[b][0]-2)&(B[b][1]>B[a][0]-2)).all():continue
  d=ca.min_distance_single(quick(b,h))
  if d>1.42:continue
  print(a,b,j,'gap',round(d,3),flush=True)
  if d<.01:
   for s in g.intersect(h).Solids():print('CLASH',round(s.Volume(),4),bb(s).round(2))
print('done')
