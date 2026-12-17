from pm import *
import sys
def issues(m):
 ms=ml.MeshSet();ms.add_mesh(ml.Mesh(m.vertices.copy(),m.faces.astype(np.int32)));ms.compute_selection_by_self_intersections_per_face()
 ids=ms.current_mesh().face_selection_array()
 return ids
def tmfm(n):
 a=n.to_mesh();return tm.Trimesh(a.vert_properties[:,:3],a.tri_verts)
def test(path):
 p=tm.load(path);q=issues(p)
 print('src mesh',p.volume,p.is_volume,p.body_count,q.sum())
 n=M(p)
 print('main',n.status(),n.volume(),n.num_tri())
 for t in [1e-5,5e-5,.0001,.0003,.0005,.001,.0015,.002,.003,.004,.005,.007,.01]:
  h=tmfm(n.simplify(t))
  bads=issues(h)
  print(t,h.is_volume,len(h.faces),h.body_count,bads.sum(),round(h.volume-p.volume,4),flush=True)
  if h.is_volume and not bads.any():
   h.export('clean16.stl')
   break
if __name__=='__main__':test(sys.argv[1])
