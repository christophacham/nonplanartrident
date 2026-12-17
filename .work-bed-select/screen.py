from verify import *
from collections import defaultdict
import json,base64,gzip
ROOT=out
exec('def scene():'+Path('../.working-bed-wire/check.py').read_text().split('def scene():')[1].split('def objects')[0])
d=defaultdict(list)
for n,c,v,f in scene():
 if n in ('fl','fr','rear','plate'):continue
 d[n].append(tm.Trimesh(v,f,process=False))
obs=tm.collision.CollisionManager()
for n,gs in d.items():obs.add_object(n,tm.util.concatenate(gs))
print(list(d))
for k,n,g,c in moving():
 if not (k.startswith('s') or k in ['tube0','tube1','bolt0','bolt1','h38','h27','h33']):continue
 mm=mesh(g)
 gap,p=obs.min_distance_single(mm,return_name=True)
 if gap<.85:print(k,n,'to',p,round(gap,3),mm.bounds.mean(0).round(1))
