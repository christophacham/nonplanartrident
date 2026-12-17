from pathlib import Path
import numpy as np,trimesh as tr,manifold3d as m
def solid(t):
 x=m.Manifold(m.Mesh(vert_properties=np.array(t.vertices,dtype=np.float32),tri_verts=np.array(t.faces,dtype=np.uint32)))
 assert x.status()==m.Error.NoError
 return x
def toTr(x):
 a=x.to_mesh()
 t=tr.Trimesh(a.vert_properties[:,:3],a.tri_verts)
 print("mesh stats", t.is_volume,len(t.faces),sum(~t.nondegenerate_faces()),sum(~t.unique_faces()),t.area_faces.min(),flush=True)
 assert t.is_volume
 return t
def geometry(n):
 T=np.diag([-1.,1.,-1.,1.]);T[:3,-1]=[-195,-195,-500]
 blank=tr.load(list(Path('../outputs/R2 250/Heat-set deck').glob('0%d *.stl'%n))[0])
 from shapely.geometry import Polygon
 import cadquery as cq
 inkParts=[]
 for obj in cq.Shape.importBrep('ink%d.brep'%n).Solids():
  face=max(obj.Faces(),key=lambda f:f.Center().z)
  def outline(w):
   pts,_=w.sample(.0025)
   return [(-v.x-195,v.y-195)for v in pts]
  p=Polygon(outline(face.outerWire()),[outline(w)for w in face.innerWires()]).simplify(.001)
  assert p.is_valid
  q=tr.creation.extrude_polygon(p,.6,engine='earcut')
  assert q.is_volume
  inkParts.append(q)
 ink=tr.util.concatenate(inkParts)
 print('ink volume',ink.volume,flush=True)
 # Render the two meshes in exactly the original face-down print coordinate system.
 ib=ink.copy();ib.vertices[ib.vertices[:,2]<.2,2]=-.2
 sm=solid(blank);it=solid(ink);core=sm-solid(ib)
 gap=sm.volume()-core.volume()-it.volume()
 print(n,'missing volume',gap,'overlap',(core^it).volume(),flush=True)
 assert abs(gap)<.021 and abs((core^it).volume())<.004
 s=toTr(core);p=toTr(it)
 assert len(s.split())==1 and len(p.split())==(4 if n==2 else 20)
 print('bodies',n,s.bounds,p.bounds,flush=True)
 s.export('shell%d.stl'%n);p.export('color%d.stl'%n)
if __name__=='__main__':
 for n in [2,3]:geometry(n)
