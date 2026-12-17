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
 if "fixblack" in name:
  b.ops.object.shade_smooth_by_angle(angle=.52)
 if bevel:
  q=ob.modifiers.new('Edge highlights','BEVEL');q.width=bevel*.01;q.segments=3;q.limit_method='ANGLE';q.angle_limit=.32;q.use_clamp_overlap=True;q.harden_normals=True
  q=ob.modifiers.new('Area normals','WEIGHTED_NORMAL');q.keep_sharp=True
 return ob
def part(name,mat,bevel=.1,dx=0,dy=0):
 ob=place(name,mat,bevel);ob.location.x+=(195+dx)*.01;ob.location.y+=(-195+dy)*.01;return ob
for name in ['Rch508','Rch509','Rch510','Rch504','Rch505']:
 part(name,alu,.26)
for j in [489,499]:part('Rch'+str(j),rubber,.18)
for k in [235,248,251]:part('Rplug'+str(k),grill,.15)
for k in [231,250,258,261]:part('Rplug'+str(k),alu,.07)
for k in ['L','R']:
 part('ch'+k+'foot',plastic,.22);part('ch'+k+'pad',red,.24)
for k in [2,3]:
 part('tidySide'+str(k),plastic,.09)
 for j in range(3):part('clamp'+str(k)+str(j),plastic,.22)
 part('hiddenbolts'+str(k),alu,.1)
for j in [0,1]:part('Rspace'+str(j),grill,0)
for j in [0,1,2,3,5,6,8,9]:part('sidefan'+str(j),rubber,.06,(-.8 if j<4 else .8))
part('endsRev',plastic,.15)
mesh=mat('Woven black',(.014,.018,.022),.46,0,.24)
for k in [2,3,4,5]:part('screena'+str(k),mesh,.025)
def rect(loc,dims,material):
 b.ops.mesh.primitive_cube_add(size=1,location=loc)
 o=b.context.object;o.dimensions=dims;o.data.materials.append(material)
for x in [-1.95,1.95]:
 part("../flush/post"+str(1 if x>0 else -1),alu,.28,-195)
rect((0,0,1.02),(3.695,3.69,.04),rubber)
rect((0,0,.17),(3.69,3.69,.03),rubber)
rect((0,1.78,.55),(1.28,.055,.68),grill)
rect((0,.3,.55),(2.94,2.6,.64),grill)
for name in ['leftshell','rightshell']:part(name,plastic,.18,-195)
for name in ['leftpad','rightpad']:part(name,red,.15,-195)
part('rimblack',plastic,0,-195);part('fineaccent',red,.08,-195)
part('../flush/glass',display,.22,-195) if os.path.exists('../flush/glass.stl') else part('glass',display,.1,-195)
part('lcd',lcd,.02,-195)
part('base16',alu,.35,-195)
for k in (8,13):part('base'+str(k),rubber,.2,-195)

b.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.002))
b.context.object.data.materials.append(base)
def point(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def light(pt,power,size,w,color,target=(0,0,.5)):
 b.ops.object.light_add(type='AREA',location=pt)
 l=b.context.object;l.data.energy=power;l.data.shape='RECTANGLE';l.data.size=size;l.data.size_y=w;l.data.color=color;point(l,target)
light((-2.9,-3.4,4.5),315,4.4,2.1,(.94,.97,1))
light((4.2,1.2,1.2),195,2.8,3.1,(1,.91,.86))
light((-.7,5.1,3.3),345,5.2,1.15,(.87,.92,1))
light((.7,-4.2,.65),35,1.4,1,(1,.97,.96))
b.ops.object.camera_add();cam=b.context.object;scene.camera=cam;cam.data.type='ORTHO'
def render(k,angle,center,s,wh):
 cam.location=Vector(center)+Vector(angle).normalized()*10
 scene.render.resolution_x,scene.render.resolution_y=wh
 cam.data.ortho_scale=s
 point(cam,center)
 scene.render.filepath=os.path.abspath('final/'+k+'.png')
 b.ops.render.render(write_still=True)


render('assembled',(.74,-1,.19),(0,-.16,.64),6.27,(1700,664))
render('assembledrear',(.81,1,.181),(0,.10,.60),6.25,(1700,632))
render('sidefinish',(1,.13,.115),(1.89,0,.565),4.33,(1610,469))
