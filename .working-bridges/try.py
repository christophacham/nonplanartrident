from prepare import *
import manifold3d as md
m=tr.load('kit/02 Power.stl')
a=md.Manifold(md.Mesh(m.vertices.astype('float32'),m.faces.astype('uint32')))
b=a^md.Manifold.cube((14,14,16),True).translate((147,51,7))
assert b.status()==md.Error.NoError
data=b.to_mesh();p=tr.Trimesh(data.vert_properties[:,:3],data.tri_verts)
print(p.extents,p.volume,p.is_volume,len(p.split()),flush=True)
assert p.is_volume and len(p.split())==1 and abs(p.volume-14*14*8-178.46)<.5
p.apply_translation([-147,-51,0]);p.export('kit/Test C - bridge.stl')
for n,s,t in [('prepare.py',"'Test B - insert half']","'Test B - insert half','Test C - bridge']"),('finalplates.py',"projects={'D'","projects={'E':[(6,-90,170,160)],'D'"),('finalplates.py',"name={'D'","name={'E':'R2 - cable tie test','D'"),('decorate.py',"design={'D'","design={'E':[(6,170,160)],'D'"),('decorate.py',"title={'D'","title={'E':'Test a cable tie','D'"),('decorate.py',"179 if side!='Test' else 55","14 if side=='E' else 179 if side!='Test' else 55")]:
 f=Path(n);f.write_text(f.read_text().replace(s,t))
