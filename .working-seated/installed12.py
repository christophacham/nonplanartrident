from quick import *
from assemble import choice,selected
init('run12');cm=cmq();load()
print('candidate pairs',cm.in_collision_internal(return_names=True),flush=True)
for (k,b,c,g),o in selected()+marker():
 a=fast(b)
 k=k.split()[0]
 hit=cm.in_collision_single(a,return_names=True)[1]
 if k.startswith('PE'):hit={t for t in hit if t!=k[2:5]}
 other=check(a)
 if hit or other or k.startswith('TD'):print(k,hit,other,flush=True)
print('finished',flush=True)
