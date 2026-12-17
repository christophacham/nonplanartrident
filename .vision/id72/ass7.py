from arm import *
from fixtures import *
from trimesh.collision import CollisionManager
# Freeze the actual printer crop and test the intended short key, lift-off and washer bearing
base=pickle.load(open('../../.working-dd15/hw/10.pkl','rb'))
for k in 'CEFG':
 rec=pickle.load(open('r7/'+k+'.pkl','rb'))
 arm=cq.Shape.importBrep('r7/'+k+'.brep')
 p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
 a,n,t,holes=interface(k)
 rail={'C':479,'E':480,'F':477,'G':478}[k]
 frame=cq.Shape.importBrep('../../.feed43/motion/corner/frame%d.brep'%rail)
 zc=Z*(holes[0][2]+holes[1][2])*.5
 b=box(frame).mean(0);b[2]=zc[2]
 rail=frame.intersect(B(b,[28,28,128]))
 pickle.dump(('2020 upright',*tess(rail),'525b64'),open('r7/'+k+'rail.pkl','wb'))
 tool=CollisionManager()
 for h in holes:
  probe=cyl(h+n*(t+1.66),n,1.7,84.)
  assert arm.intersect(probe).Volume()<.001
  access=cyl(h+n*(t+1.66+14),unit(np.cross(n,Z)),1.55,64)
  print(k,'access',round(access.intersect(arm).Volume(),4))
 mount=CollisionManager()
 for name,v,f,c in rec[:5]:mount.add_object(name,tm.Trimesh(v,f,process=False))
 mount.add_object('rail',tm.Trimesh(*tess(frame),process=False))
 cam=tm.util.concatenate([tm.Trimesh(v,f,process=False)for name,v,f,c in rec[7:]])
 for reg in np.arange(.3,28,.65):
  h=tm.transformations.translation_matrix(u*reg)
  if mount.in_collision_single(cam,transform=h):print('blocked at',reg)
 unitwasher=cyl(o-u*8,u,6,.01).cut(cyl(o-u*9,u,3.65,3))
 print(k,'washer contact',round(arm.intersect(unitwasher).Volume()/unitwasher.Volume()*100,1),flush=True)
 if k=='G':
  for i,name,c,b,m in base:
   if i in [660,661,662]:print(i,mount.min_distance_single(m,return_name=True))
