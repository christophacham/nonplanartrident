import bpy,mathutils,pickle,numpy as np,os,sys
from mathutils import Vector
from pathlib import Path
for name in sys.argv[1:]:
 d,eye,pt,h,(w,hh)=pickle.load(open(name+'.gp','rb'))
 bpy.ops.wm.read_factory_settings(use_empty=True)
 sc=bpy.context.scene
 sc.render.engine='CYCLES';sc.cycles.samples=int(os.getenv('SPP','8'));sc.cycles.use_denoising=True;sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=2
 sc.render.threads_mode='FIXED';sc.render.threads=12
 sc.render.resolution_percentage=int(os.getenv('SIZE','100'));sc.render.resolution_x=w;sc.render.resolution_y=hh;sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG'
 sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
 sc.world=bpy.data.worlds.new('Light');sc.world.color=(.69,.74,.78)
 scale=.01
 mats={}
 def mat(col):
  if col in mats:return mats[col]
  m=bpy.data.materials.new(col);m.use_nodes=True
  s=m.node_tree.nodes.get('Principled BSDF')
  steel=col in ['98A9B9','C6D1D9','DD9640','BC7243','9baab8','9aa9b7']
  rgb=np.array(list(bytes.fromhex(col)))/255
  rgb=rgb**2.16
  if col in ['DB172B','df202c']:rgb=[.61,.006,.013]
  if col=='C6D1D9':steel=False
  s.inputs['Base Color'].default_value=(*rgb,1)
  s.inputs['Metallic'].default_value=.65 if steel else .12
  s.inputs['Roughness'].default_value=.31 if steel else .41
  mats[col]=m;return m
 for label,objs in d.items():
  for c,(v,f,n) in objs.items():
   g=bpy.data.meshes.new(c);g.vertices.add(len(v));g.vertices.foreach_set('co',(v*scale).ravel())
   g.loops.add(f.size);g.loops.foreach_set('vertex_index',f.ravel())
   g.polygons.add(len(f));g.polygons.foreach_set('loop_start',np.arange(0,len(f)*3,3,dtype='i'))
   g.update(calc_edges=True);g.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
   o=bpy.data.objects.new(label,g);sc.collection.objects.link(o);o.data.materials.append(mat(c))
 def orient(o,vec):
  o.location=Vector(pt)*scale+Vector(vec)
  o.rotation_euler=(-Vector(vec)).to_track_quat('-Z','Y').to_euler()
 cam=bpy.data.cameras.new('ortho');cam.type='ORTHO';cam.ortho_scale=h*scale*w/hh
 co=bpy.data.objects.new('Lens',cam);sc.collection.objects.link(co);sc.camera=co;orient(co,np.array(eye)*12.)
 def lamp(p,power,size,c):
  d=bpy.data.lights.new('Softbox','AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=c
  o=bpy.data.objects.new('Light',d);sc.collection.objects.link(o);o.data=d;orient(o,p)
 lamp((-3.6,-4.7,5.8),630,4,(1,.95,.92))
 lamp((5,-2.5,2.4),400,3.5,(.83,.91,1))
 lamp((-.6,5,4.8),870,3,(.82,.92,1))
 lamp((1,-3,-3),95,3,(1,.89,.8))
 sc.render.filepath=str(Path(name+'-beauty.png').resolve());bpy.ops.render.render(write_still=True)
