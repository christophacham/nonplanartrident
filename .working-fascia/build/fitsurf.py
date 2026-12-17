from bbfast import *
import sys
a=loadm(sys.argv[1])
for f in ['../w0','../w1','../w2','../w3','leftshell','rightshell','leftpad','rightpad','52','50','53','56']:
 if not os.path.exists(f+'.stl'):continue
 t=tr.load(f+'.stl');cm=tr.collision.CollisionManager();cm.add_object('other',t)
 if cm.in_collision_single(mesh(a)):print('hit',f,(a^loadm(f)).volume())
 else:print('gap',f,round(cm.min_distance_single(mesh(a)),2))
