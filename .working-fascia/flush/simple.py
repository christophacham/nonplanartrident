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
 b.ops.wm.stl_import(filepath=os.path.abspath(name+'.stl' if os.path.isfile(name+'.stl') else '../ideas/'+name+'.stl'),use_facet_normal=False)
 ob=b.context.object
 ob.scale=(.01,.01,.01);ob.location.z=6.01
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 data=ob.data;data.materials.append(m)
 if "openblack" in name:
  b.ops.object.shade_smooth_by_angle(angle=.52)
 if bevel:
  q=ob.modifiers.new('Edge highlights','BEVEL');q.width=bevel*.01;q.segments=3;q.limit_method='ANGLE';q.angle_limit=.32;q.use_clamp_overlap=True;q.harden_normals=True
  q=ob.modifiers.new('Area normals','WEIGHTED_NORMAL');q.keep_sharp=True
 return ob
place('zmount',plastic,.1);place('motor',rubber,.15)
for n in [8,13]:place('base'+str(n),rubber,.4)

for n in [10,15]:place('base'+str(n),red,.3)
for n in ['base16','post1','post-1','-1endtop','1endtop']:place(n,alu,.58)
for n in ['end2','end3']:place(n,plastic,.24)
place('interior',rubber,.3) if os.path.isfile('interior.stl') else None
place('spacer',grill)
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

sz=int(os.getenv('SZ','840'))
def sides(name):
 for i in [-1,1]:
  render(name+('L' if i<0 else 'R'),(i,-.011,.09),(i*1.93,.62,.508),1.49,(sz,int(sz*.7)))
def corner(name,s=-1):
 render(name+'corner',(.79*s,-1,.46),(s*1.70,.024,.52),1.74,(sz,int(sz*.74)))
def face(name):
 render(name+'face',(0,-1,.125),(0,-.12,.605),4.52,(sz,int(sz*.31)))
def view(name):
 render(name+'view',(-.34,-1,.31),(-.12,.05,.645),4.76,(sz,int(sz*.406)))
def zoom(name):
 render(name+'zoom',(-.42,-1,.15),(-1.57,-.15,.50),1.43,(sz,int(sz*.87)))
def joint(name):
 render(name+'joint',(-.94,-1,.17),(-1.77,.165,.47),1.85,(sz,int(sz*.665)))
def zoomR(name):
 render(name+'zoomR',(.42,-1,.15),(1.57,-.15,.50),1.43,(sz,int(sz*.87)))
def sweep(name):
 render(name+'sweep',(-.73,-1,.32),(-.38,.22,.55),4.91,(sz,int(sz*.46)))
for k in sys.argv[1:]:
 if k=='ref' or k=='old':
  obs=[place('../black',plastic,.3),place('../red',red,.14)]
 else:
  obs=[place('../build/openblack',plastic,0),place('../build/accent',red,.12)]
 obs.extend([place("../build/rightshell" if n==9 else "../build/leftshell",plastic,.26) for n in [9,14]])
 if k=='ref':
  sides('ref');corner('ref')
 else:
  for a in os.getenv('VIEWS','view face corner').split():globals()[a](k)
 for obj in obs:b.data.objects.remove(obj,do_unlink=True)
