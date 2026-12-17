from quick import *
init('last');cm=cmq();load()
print('cross',cm.in_collision_internal(return_names=True)[1])
for i in [485,458,22,21,20,370,441,415,405,201,157,330,17]:
 q=select('clast.json')[i]
 for d in [0,.35,.8,1.2,1.8,2.45]:
  o=fast(drawn(i,q['h']+d));hit,n=cm.in_collision_single(o,return_names=True)
  p=check(o)
  if not hit and not p:print(i,round(q['h']+d,2),' '.join(q['w']),flush=True);break
 else:print('omit',q,n,p,flush=True)
