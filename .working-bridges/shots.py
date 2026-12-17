import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import bpy as b,math,os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.use_denoising=True;s.cycles.max_bounces=4;s.render.threads_mode='FIXED';s.render.threads=12
s.render.resolution_percentage=100
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('sky');s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs['Color'].default_value=(.73,.79,.9,1);s.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.6
def mat(n,rgb,rough=.43,metal=0):
 m=b.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
dark=mat('ASA',(.041,.05,.061));dark2=mat('ASA in shadow',(.035,.044,.055));gold=mat('Heat set',(.87,.47,.115),.27,.74);base=mat('Paper',(.7,.75,.78),.65)
def place(n,m):
 b.ops.wm.stl_import(filepath=os.path.abspath(n+'.stl'));o=b.context.object;o.scale=(.01,.01,.01);b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
 q=o.modifiers.new('FDM edge','BEVEL');q.width=.0016;q.segments=2;q.limit_method='ANGLE';q.angle_limit=.46;q.use_clamp_overlap=True;q.harden_normals=True
 return o
panels=[place('new'+str(i),dark if i in (1,4) else dark2) for i in range(1,5)]

brass=place('brassnew',gold);org=place('brassold',gold)
b.ops.mesh.primitive_plane_add(size=100,location=(0,0,-.002));b.context.object.data.materials.append(base)
def point(ob,p):ob.rotation_euler=(Vector(p)-ob.location).to_track_quat('-Z','Y').to_euler()
for pt,en,size,hue in [((-2.6,-2.4,4.5),300,4.5,(.91,.96,1)),((3.9,1.8,2.1),210,2,(1,.88,.73)),((-.9,3,.95),125,2.8,(.87,.94,1))]:
 b.ops.object.light_add(type='AREA',location=pt);v=b.context.object;v.data.energy=en;v.data.size=size;v.data.color=hue;point(v,(0,0,0))
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO'
def render(n,ctr,vec,scale,wh):
 cam.location=Vector(ctr)+Vector(vec).normalized()*8;point(cam,ctr);cam.data.ortho_scale=scale;s.render.resolution_x,s.render.resolution_y=wh;s.render.filepath=os.path.abspath(n+'.png');b.ops.render.render(write_still=True)

render('Overview',(0,0,.1),(.04,-.39,1),4.21,(1250,1180))
render('leftDetail',(1.47,-.37,.095),(.84,.38,.52),.301,(840,535))
render('midDetail',(.08,.81,.105),(-.89,.34,.5),.297,(840,535))
tie=place('demo',mat('Tie',(.04,.69,.53)))
render('demoDetail',(.08,.81,.113),(-.89,.34,.5),.297,(840,535))
