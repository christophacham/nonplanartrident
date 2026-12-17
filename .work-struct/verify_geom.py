from structure import *
for k in (0,1,2):
 a=[replace_station(r,k)for r in [*mount_new(k),*holder(k),*mech(k)]]
 print('local',k,list(hits(a)),flush=True)
for k,(x,y) in enumerate(corners):
 H=post(x+CART,y,-30,6,1.46)
 print('driver',k,'no shaft',carrier().distance(H),[(n,round(g.distance(H),3)) for n,g,c,m in eyeGroup() if g.distance(H)<1])
print('revised',len(revised()),flush=True)
checks(revised())
print('finished')
