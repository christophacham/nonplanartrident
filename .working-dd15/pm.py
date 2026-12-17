from collar import *
import pymeshlab as ml
def bad(m):
 ms=ml.MeshSet();ms.add_mesh(ml.Mesh(m.vertices.copy(),m.faces.astype(np.int32)))
 ms.compute_selection_by_self_intersections_per_face()
 return ms.current_mesh().face_selection_array().sum()
def prints():
 m=tm.load(root/'outputs/DownDraft14/Nonplanar 4010 cover.stl')
 m.vertices=m.vertices[:,[1,2,0]]+[-30.52991772,-29.4058313,14.99917981]
 n=M(m)
 assert str(n.status()).endswith('NoError') or n.volume()>12000
 for sign in [-1,1]:
  n=n-M(mesh(relief(sign)))
  n=n+M(mesh(collar(sign)))
 a=n.to_mesh()
 obj=tm.Trimesh(a.vert_properties[:,:3],a.tri_verts)
 print('mesh',obj.is_volume,obj.volume,obj.body_count,bad(obj))
 obj.export('volume.stl')
 obj.vertices=obj.vertices[:,[2,0,1]]
 obj.vertices-=obj.bounds[0]
 obj.export(out/'DD15 - print face down.stl')
 result=tm.load(out/'DD15 - print face down.stl')
 print('print',result.is_volume,result.volume,result.body_count,bad(result),result.bounds)
 assert result.is_volume and result.body_count==1 and not bad(result)
if __name__=='__main__':prints()
