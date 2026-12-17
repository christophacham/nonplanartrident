from clean import *
import trimesh as tm,manifold3d as md,zipfile,json,xml.etree.ElementTree as et
m=tm.load('Direct/Rear skirt.stl')
assert m.is_volume and m.body_count==1
with zipfile.ZipFile('Direct/03 - Rear.3mf') as z:
 d=json.loads(z.read('Metadata/project_settings.config'))
 print([d[k] for k in ('printer_model','wall_generator','layer_height','sparse_infill_density','brim_width','enable_support')])
 assert z.testzip() is None and not any(n.endswith('.gcode') for n in z.namelist())
 f=et.fromstring(z.read('3D/Objects/object_1.model'))
 t=tm.Trimesh([[float(p.get(k)) for k in 'xyz']for p in f.findall('.//{*}vertex')],[[int(p.get(k)) for k in ('v1','v2','v3')]for p in f.findall('.//{*}triangle')])
 print(t.bounds,t.is_volume,t.volume-m.volume,flush=True)
 assert t.is_volume and t.body_count==1 and abs(t.volume-m.volume)<.2
o=md.Manifold(md.Mesh(np.asarray(m.vertices,dtype='f'),np.asarray(m.faces,dtype='uint32')))
print('first layer',len(o.slice(.1).decompose()),flush=True)
