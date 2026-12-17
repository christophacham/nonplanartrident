from headers import q,tr,np
import json
for k,label in [['35_5','H07'],['35_8','H06']]:
 v,f=q[k];m=tr.Trimesh(v,f);cm=tr.collision.CollisionManager();cm.add_object('socket',m)
 for n,a,b in json.load(open('plugs.json')):
  if label not in n:continue
  for i in range(3):
   for s in [-1,1]:
    d=.0;u=.85
    for it in range(14):
     e=np.array(a);h=np.array(b);v=(u+d)/2
     if s<0:e[i]-=v
     else:h[i]+=v
     t=tr.creation.box(h-e);t.apply_translation((h+e)*.5)
     if cm.in_collision_single(t):u=v
     else:d=v
    print(n,i,s,round(d,4))
