from bounds import *
import trimesh as tm
from trimesh.collision import CollisionManager
q=CollisionManager()
for k,v,f,c in pickle.load(open('snug/G.pkl','rb'))[7:]:q.add_object(k,tm.Trimesh(v,f,process=False))
for i,n,c,b,m in load('.working-dd15/hw/10'):
 if i not in [52,56,478,47,100]:continue
 print(i,n[-20:],[(dx,round(q.min_distance_single(m,tm.transformations.translation_matrix([dx,0,0])),2))for dx in [0,4,6,11,20]])
