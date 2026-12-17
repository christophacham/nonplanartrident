from show80 import *
from nozzle74 import camera
for label,m in [('neck',module['EZON Objective']),('33',fan['33']),('34',fan['34'])]:
 cm=CollisionManager();cm.add_object('insert',m)
 col,dat=cm.in_collision_single(red,return_data=True)
 if col:
  p=np.array([row.point for row in dat]);print(label,p.min(0),p.max(0))
  q1=(p-P)@np.array([X,U,D]).T;print(q1.min(0),q1.max(0))
k=optic(dict((n,g) for n,g,c in camera())['Objective'])
i=q.intersect(k);print('overlap',i.Volume(),bounds(i)if i.Volume()>0 else None)
print('profile',q.Volume(),q.isValid())
