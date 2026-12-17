from arm import *
import zipfile,json,xml.etree.ElementTree as etree
for x,names in [('gauge',['Seat test']),('r7',['E','F','C','G'])]:
 with zipfile.ZipFile(x+'-slice/studio.3mf') as z:
  opt=json.loads(z.read('Metadata/project_settings.config'))
  print(x,[(t,opt[t]if not isinstance(opt[t],list)else opt[t][0])for t in ['enable_support','filament_type','layer_height','sparse_infill_density','sparse_infill_pattern','wall_loops']])
  root=etree.fromstring(z.read('3D/3dmodel.model'))
  for j,item in enumerate(root.findall('.//{*}item')):
   pos=np.array(item.attrib['transform'].split(),float).reshape(4,3)
   obj=etree.fromstring(z.read('3D/Objects/object_%s.model'%(1+j)))
   v=np.array([[float(e.attrib[i])for i in 'xyz']for e in obj.findall('.//{*}vertex')])
   f=np.array([[int(e.attrib[i])for i in ['v1','v2','v3']]for e in obj.findall('.//{*}triangle')])
   m=tm.Trimesh(v@pos[:3]+pos[3],f)
   g=tm.load('r7/'+names[j]+'.stl');a=m.area_faces[(m.triangles[:,:,2]<.0005).all(1)].sum()
   print(names[j],m.is_volume,m.bounds.round(2).ravel(),a,round(m.volume/g.volume,6))
   assert m.is_volume and abs(m.volume/g.volume-1)<.00005 and abs(m.bounds[0,2])<.00005 and a>400
   assert (m.bounds[0,:2]>0).all() and (m.bounds[1,:2]<[340,320]).all()
g=tm.load('../../outputs/R2 250/81 Screwless DownDraft/81 Faceplate.stl')
print('separate toolhead, faceplate',g.is_volume,g.extents,g.area_faces[g.triangles[:,:,2].max(1)<.0005].sum())
