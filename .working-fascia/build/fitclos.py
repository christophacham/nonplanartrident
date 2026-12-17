import trimesh as tr,numpy as np
from math import sin,cos,pi
body=tr.load('closed.stl')
m=tr.collision.CollisionManager()
m.add_object('tray',body)
for n in ['leftshell','rightshell','leftpad','rightpad','../flush/end2','../flush/end3','../ideas/plug1','../ideas/plug4','../ideas/plug7','../ideas/plug10']:
 e=tr.load(n+'.stl');print(n,round(m.min_distance_single(e),4))
