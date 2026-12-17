from flushside import *
import manifold3d as md
def manifold(n):
 m=tr.load(n+'.stl');a=md.Manifold(md.Mesh(m.vertices.astype('float32'),m.faces.astype('uint32')))
 print(n,a.status(),a.volume(),flush=True)
 return a
def compute(i):
 a=manifold({2:'sideLive2',3:'sideLive3',4:'endsRev'}[i])
 for j in range(1+(i==4)):
  a=a+manifold('inset%d%d'%(i,j))
 print('all',a.volume(),len(a.decompose()),flush=True)
 t=a.to_mesh()
 m=tr.Trimesh(t.vert_properties[:,:3],t.tri_verts)
 print('flaws',m.is_volume,len(m.faces),sum(~m.nondegenerate_faces()),flush=True)
 m.export('trymesh%d.stl'%i)
if __name__=='__main__':compute(int(sys.argv[1]))
