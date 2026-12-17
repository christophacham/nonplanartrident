from make import *
extra={
'R':[(1.65,-.85,-1.45,.90),(-2.15,-.65,-.5,.9)],
'S':[(1.25,-.65,-1,.85),(-.45,-1.2,.35,.85)],
'T':[(.05,-.95,-.3,.87),(-2.45,-.95,-1.1,.87)],
'U':[(1.15,-.55,-1.4,.85),(-1.9,-.6,.75,.85)],
}
for n in sys.argv[1:]:
 for k,p in zip([36,37],extra[n]):
  m=geom(k,*p)
  M=mf.Manifold(mf.Mesh(m.vertices.astype('f'),m.faces.astype('uint32')))
  q=M.simplify(.002).to_mesh();t=tm.Trimesh(q.vert_properties[:,:3],q.tri_verts)
  assert t.is_volume
  t.export(n+str(k)+'.stl')
  print(n,k,len(t.faces),t.volume,t.bounds[0][2],flush=True)
