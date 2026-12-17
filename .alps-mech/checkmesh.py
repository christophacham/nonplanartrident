from cartridge import *
import manifold3d as mf
from itertools import combinations
m=pickle.load(open('alps.pkl','rb'));boxes=np.array([v.bounds for n,c,v in m]); bodies=[]
for i,(n,c,t) in enumerate(m):
 if not t.is_volume:
  t.merge_vertices(digits_vertex=5)
  t.update_faces(t.nondegenerate_faces());t.update_faces(t.unique_faces());t.remove_unreferenced_vertices()
  t.fill_holes()
 b=mf.Manifold(mf.Mesh(t.vertices.astype('float32'),t.faces.astype('uint32')))
 if b.status()!=mf.Error.NoError:print('miss',n,i,b.status(),flush=True)
 bodies.append(b)
for i,j in combinations(range(len(m)),2):
 if j<20 or min(np.minimum(boxes[i,1],boxes[j,1])-np.maximum(boxes[i,0],boxes[j,0]))<.00004: continue
 n1,n2=m[i][0],m[j][0]
 if abs(v:=(bodies[i]^bodies[j]).volume())>.001: print('vol',round(v,5),n1,n2,flush=True)
