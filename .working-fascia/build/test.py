from join import *
import trimesh as tr
s=tr.load("full.stl")
print('full mesh',s.is_volume,s.is_watertight,len(s.faces),s.volume,len(s.split(only_watertight=False)))
m=tr.collision.CollisionManager();m.add_object('skin',s)
for n in ['../flush/foot9','../flush/foot14','../ideas/glass','../ideas/base16','../flush/test23','../flush/test2','../flush/test5']+['../flush/test'+str(i) for i in range(24,32)]+['../w'+str(i) for i in range(4)]+['../ideas/plug'+str(i) for i in [1,4,7,10]]+['52','50','53','56']:
 if not Path(n+'.stl').exists():continue
 p=tr.load(n+'.stl')
 d,dd=m.min_distance_single(p,return_data=True)
 print(n,round(d,5),dd.point('skin').round(2),flush=True)
for n in ['main','accent']: print(n,tr.load(n+'.stl').is_volume)
