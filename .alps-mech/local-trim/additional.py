from pathlib import Path
import numpy as np,pickle,cadquery as cq, trimesh as tm
a=cq.Assembly.load(str(next(Path.cwd().glob('77A*.step'))),importType='STEP')
cache=pickle.load(open('../../.working-loom/obs.pkl','rb'))
for b in a.children:
 k=b.name.split()[1]
 pre={'A32':'T f63','Z2':'955 ','Z3':'928 ','Z4':'993 '}[k]
 v,f=next(o for n,o in cache.items() if n.startswith(pre))
 x=b.obj.moved(a.loc*b.loc)
 t,y=x.tessellate(.006,.08)
 q=tm.Trimesh(np.array([j.toTuple() for j in t]),y)
 r=tm.collision.CollisionManager();r.add_object('motor_or_tail',tm.Trimesh(v,f))
 print(k,'collision',r.in_collision_single(q),'gap',r.min_distance_single(q),flush=True)
