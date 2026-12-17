from cartridge import *
from check import *
p=pickle.load(open('groups.pkl','rb'));l=p['Loom']
for n,c,m in l:print(n,m.bounds.round(3).flatten(),m.is_volume,len(m.faces),flush=True)
for k,g in p.items():
 print(k,(cm(g).in_collision_other(cm(l),return_names=True) if k!='Loom' else cm(l).in_collision_internal(return_names=True)),flush=True)
a=merged(p)
for n,g in [('dock',dock().filtered(lambda n:'wiper' not in n)),('head',get('head'))]:
 print(n,cm(a).in_collision_other(cm(g),return_names=True),cm(a).min_distance_other(cm(g),return_names=True),flush=True)
