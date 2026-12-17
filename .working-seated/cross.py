from mesh import *
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool
def fast(shape):
 BRepMesh_IncrementalMesh(shape.wrapped,.014,False,.165,False)
 vs=[];fs=[];ix=0
 from OCP.TopLoc import TopLoc_Location
 for f in shape.Faces():
  loc=TopLoc_Location()
  m=BRep_Tool.Triangulation_s(f.wrapped,loc)
  if m is None:continue
  trf=loc.Transformation()
  vs.extend([m.Node(i+1).Transformed(trf).Coord() for i in range(m.NbNodes())])
  fs.append(np.array([m.Triangle(i+1).Get()for i in range(m.NbTriangles())])+ix-1);ix+=m.NbNodes()
 return tr.Trimesh(vs,np.vstack(fs),process=False)
import mesh
mesh.obj=fast
if __name__=='__main__':
 init(sys.argv[1]);ass=makecables();load()
 cm=tr.collision.CollisionManager()
 for k,s,c,g in ass:
  a=fast(s);key=k.split()[0];cm.add_object(key,a)
  if not k.startswith('H'):
   q=check(a)
   if q:print(key,q,flush=True)
 print(sorted(cm.in_collision_internal(return_names=True)[1]),flush=True)
 for (k,s,c,g),_ in special():
  a=fast(s);key=k.split()[0];print(key,cm.in_collision_single(a,return_names=True)[1],check(a),flush=True)
