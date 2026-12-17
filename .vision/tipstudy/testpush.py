from solid76 import *
from trimesh.collision import CollisionManager
rec=pickle.load(open('v76/kit.pkl','rb'))
device=tm.util.concatenate([tm.Trimesh(v,f,process=False)for k,v,f,c in rec if k.startswith('EZON')])
parts=pickle.load(open('v76/C.pkl','rb'))
# clearance when retracting the jaws by hand, static fixture only
s=cq.Shape.importBrep('v76/C.brep')
for side in [-1,1]:s=s.cut(mount(B([3.29*side,0,4.5],[2.25,2.59,9.8])))
t=mesh(s)
cm=CollisionManager();cm.add_object('seat',t)
for i in range(111):
 tr=tm.transformations.translation_matrix(-D*i*.10)
 if cm.in_collision_single(device,transform=tr):print('block',i)
print('seated',cm.min_distance_single(device))
ck=CollisionManager();ck.add_object('socket',parts[1])
print('seat clearance with fingers',ck.min_distance_single(device))
print('tip',P,'D',D,'target',target,'near',np.linalg.norm(P-target))
