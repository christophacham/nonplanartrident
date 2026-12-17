import sys; sys.path.insert(1,"../.alps-lift")
import pickle,numpy as np,trimesh as tm
w=pickle.load(open('harness60.pkl','rb'));w={n.split()[0]:m for n,c,m in w}
hardware=pickle.load(open('../.working-loom/obs.pkl','rb'))
import manifold3d as mf
def solid(m):
 m.merge_vertices(digits_vertex=5); m.update_faces(m.nondegenerate_faces());m.update_faces(m.unique_faces());m.remove_unreferenced_vertices()
 if not m.is_watertight:m.fill_holes()
 s=mf.Manifold(mf.Mesh(m.vertices.astype('float32'),m.faces.astype('uint32')));print('watertight',m.is_volume,s.status())
 return s
for start,k in [('955 ','Z2'),('928 ','Z3'),('993 ','Z4'),('T f63','A32')]:
 v,f=next(v for n,v in hardware.items() if n.startswith(start));m=tm.Trimesh(v,f)
 print(start,k,m.bounds)
 q=w[k]
 print('wire',q.bounds)
 vol=solid(m)^solid(q)
 print('vol',vol.volume(),'bbox',vol.bounding_box(),flush=True)
 if k=='A32':continue
 sel=v[v[:,1]<336.59] if k=='Z3' else v[v[:,1]>57.4]
 print(sel.min(0),sel.max(0),np.unique(sel,axis=0)[:12])
