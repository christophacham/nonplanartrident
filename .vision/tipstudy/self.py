from nozzle74 import *
import trimesh as tm
pieces=list(parts())
ls=[]
for i,(k,g,c) in enumerate(pieces):
 assert g.isValid() and len(g.Solids())==1,k
 q=tm.Trimesh(*tess(g));r=bb(g);d=tm.collision.CollisionManager()
 if not q.is_volume:print('STL',k,flush=True)
 d.add_object(k,q)
 for j,(n,b,_)in enumerate(pieces[:i]):
  if (np.minimum(r[1],bb(b)[1])-np.maximum(r[0],bb(b)[0])).min()<1e-5:continue
  if d.min_distance_single(ls[j])>.005:continue
  u=g.intersect(b)
  if u.Volume()>1e-5:print(k,n,round(u.Volume(),5),bb(u).flatten().round(2),flush=True)
 ls.append(q)
print('checked',len(pieces))
