import bpy as b
import math,sys,os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
scene=b.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=int(os.getenv('NS','6'))
scene.cycles.use_adaptive_sampling=True
scene.cycles.use_denoising=True
scene.cycles.max_bounces=5
scene.cycles.diffuse_bounces=2
scene.render.threads_mode='FIXED'
scene.render.threads=14
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.world=b.data.worlds.new('Studio')
scene.world.use_nodes=True
scene.world.node_tree.nodes.get('Background').inputs['Color'].default_value=(0.76,.80,.84,1)
scene.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.55
def mat(name,color,rough,metal=0,spec=.35,coat=0,grain=False):
 m=b.data.materials.new(name);m.use_nodes=True
 a=m.node_tree.nodes['Principled BSDF']
 def v(t,l): a.inputs[t].default_value=l
 v('Base Color',(*color,1));v('Roughness',rough);v('Metallic',metal);v('Specular IOR Level',spec);v('Coat Weight',coat);v('Coat Roughness',.17)
 if grain:
  n=m.node_tree.nodes;l=m.node_tree.links
  noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=1400;noise.inputs['Detail'].default_value=1.1
  tex=n.new('ShaderNodeTexCoord');l.new(tex.outputs['Object'],noise.inputs[0])
  bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.18;bump.inputs['Distance'].default_value=.0002
  l.new(noise.outputs[0],bump.inputs['Height']);l.new(bump.outputs[0],a.inputs['Normal'])
 return m
plastic=mat('Graphite',(.029,.033,.038),.41,0,.25,.06,True)
red=mat('Signal',(.62,.001,.002),.42,.02,.15,.03,True)
alu=mat('Black anodized',(.022,.026,.031),.32,.62,.43)
rubber=mat('Rubber',(.012,.014,.015),.58,0,.25)
grill=mat('Interior',(.005,.006,.008),.57,0,.16)
display=mat('Glass',(.003,.006,.009),.17,.16,.29,.32)
lcd=mat('LCD',(.013,.022,.032),.20,.24,.29,.3)
base=mat('Floor',(.57,.605,.645),.72,0,.24)
def place(name,m,bevel=.62):
 b.ops.wm.stl_import(filepath=os.path.abspath(name+'.stl'),use_facet_normal=False)
 ob=b.context.object
 ob.scale=(.01,.01,.01);ob.location.z=6.01
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 data=ob.data;data.materials.append(m)
 if bevel:
  q=ob.modifiers.new('Edge highlights','BEVEL');q.width=bevel*.01;q.segments=3;q.limit_method='ANGLE';q.angle_limit=.32;q.use_clamp_overlap=True;q.harden_normals=True
  q=ob.modifiers.new('Area normals','WEIGHTED_NORMAL');q.keep_sharp=True
 return ob
for n in [8,13]:place('base'+str(n),rubber,.4)
for n in [9,14]:place('base'+str(n),plastic,.4)
for n in [10,15]:place('base'+str(n),red,.3)
for n in ['base16','ends']:place(n,alu,.58)
for n in ['side2','side3']:place(n,plastic,.24)
place('support',rubber,.3);place('spacer',grill)
place('glass',display,.25);place('lcd',lcd,.02)
b.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.002))
b.context.object.data.materials.append(base)
def point(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def light(pt,power,size,w,color,target=(0,0,.5)):
 b.ops.object.light_add(type='AREA',location=pt)
 l=b.context.object;l.data.energy=power;l.data.shape='RECTANGLE';l.data.size=size;l.data.size_y=w;l.data.color=color;point(l,target)
light((-2.9,-3.4,4.5),315,4.4,2.1,(.94,.97,1))
light((3.1,-1.2,2.4),135,2.8,3.1,(1,.91,.86))
light((.3,2.4,3.5),285,5.2,1.15,(.87,.92,1))
light((.7,-4.2,.65),35,1.4,1,(1,.97,.96))
b.ops.object.camera_add();cam=b.context.object;scene.camera=cam;cam.data.type='ORTHO'
def render(k,angle,center,s,wh):
 cam.location=Vector(center)+Vector(angle).normalized()*10
 scene.render.resolution_x,scene.render.resolution_y=wh
 cam.data.ortho_scale=s
 point(cam,center)
 scene.render.filepath=os.path.abspath('final/'+k+'.png')
 b.ops.render.render(write_still=True)
for k in sys.argv[1:]:
 if k=='O':objects=[place('../black',plastic,.3),place('../red',red,.14)]
 else:objects=[place('keys',plastic,.27),place(k+'body',plastic,.55),place(k+'red',red,.18),place(k+'shadow',grill,.15)]
 size=int(os.getenv('SZ','1024'))
 if os.getenv('FRONT'):render(k+'f',(0,-1,.25),(0,-.22,.585),4.54,(size,round(size*.339)))
 if os.getenv('DETAIL'):render(k+'d',(-.76,-1,.68),(-.87,-.325,.492),2.22,(size,round(size*.66)))
 if not os.getenv('SKIP'):render(k+'a',(-.27,-1,.47),(-.04,-.10,.636),4.63,(size,round(size*.41)))
 for obj in objects:b.data.objects.remove(obj,do_unlink=True)
