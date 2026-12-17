from pathlib import Path
import json,trimesh as tr,numpy as np,zipfile,uuid,copy,xml.etree.ElementTree as ET
out=Path('../outputs/R2 250/Nonplanar deck')
old=Path('../outputs/R2 250/Heat-set deck/Reprint only - 02 and 03.3mf')
z=zipfile.ZipFile(old)
p=json.loads(z.read('Metadata/project_settings.config'))
p.update(filament_colour=['#171717','#FFFFFF','#ED1C24','#FAFAFA'],flush_volumes_matrix=['0','230','480','750','700','0','700','700','223','230','0','640','178','230','255','0'],enable_prime_tower='1',prime_tower_width='42')
p['wipe_tower_x'][0]='17';p['wipe_tower_y'][0]='229'
print(p['filament_type'],p['filament_settings_id'],p['filament_ids'],p['printable_area'],flush=True)
title='Nonplanar - 02 Power and 03 Front corner'
model=z.read('3D/3dmodel.model').decode().replace('R2 - Replacement panels 02 and 03',title)
meta=ET.fromstring(z.read('Metadata/model_settings.config'))
data={}
def encode_mesh(m,k):
 v=m.vertices;f=m.faces
 assert m.is_volume and m.nondegenerate_faces().all() and m.unique_faces().all()
 verts=''.join('     <vertex x="%.10g" y="%.10g" z="%.10g"/>\n'%tuple(vv)for vv in v)
 faces=''.join('     <triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(ff)for ff in f)
 return '  <object id="'+str(k)+'" p:UUID="'+str(uuid.uuid4())+'" type="model">\n   <mesh>\n    <vertices>\n'+verts+'    </vertices>\n    <triangles>\n'+faces+'    </triangles>\n   </mesh>\n  </object>\n'
for j,n in enumerate([2,3]):
 k1=1+2*j;k2=5+j;fn='3D/Objects/object_%d.model'%(j+1)
 fl=z.read(fn).decode().split('  <object id=')[0]
 base=tr.load('shell%d.stl'%n);inlay=tr.load('color%d.stl'%n)
 R=tr.transformations.euler_matrix(0,0,-np.pi/2 if n==2 else 0)
 for a in (base,inlay):a.apply_transform(R)
 center=base.bounds.mean(0)
 for a in (base,inlay):a.apply_translation(-center)
 print('sizes',base.bounds.round(2),inlay.bounds.round(2),flush=True)
 data[fn]=(fl+encode_mesh(base,k1)+encode_mesh(inlay,k2)+' </resources>\n</model>\n').encode()
 row=next(s for s in model.splitlines() if '<component ' in s and fn in s)
 model=model.replace(row,row+'\n'+row.replace('objectid="%d"'%k1,'objectid="%d"'%k2).split('p:UUID=')[0]+'p:UUID="'+str(uuid.uuid4())+'" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>')
 obj=meta.findall('object')[j]
 label=['02 Power - Nonplanar waves','03 Front corner - nonplanarslicer.com'][j]
 obj.find("metadata[@key='name']").set('value',label)
 obj.find("metadata[@face_count]").set('face_count',str(len(base.faces)+len(inlay.faces)))
 part=obj.find('part')
 part.find('mesh_stat').set('face_count',str(len(base.faces)))
 for i,sub in enumerate([part,copy.deepcopy(part)]):
  sub.find("metadata[@key='name']").set('value',(['02 Power - black','03 Front - black'][j] if i==0 else ['Nonplanar waves - red','nonplanarslicer.com - white'][j]))
  sub.find("metadata[@key='source_file']").set('value',label+'.3mf')
  sub.find("metadata[@key='source_volume_id']").set('value',str(i))
  ET.SubElement(sub,'metadata',{'key':'extruder','value':str(1 if i==0 else n+1)})
  if i:
   sub.set('id',str(k2));sub.set('uuid',str(uuid.uuid4()));sub.find('mesh_stat').set('face_count',str(len(inlay.faces)));obj.append(sub)
meta.find("plate/metadata[@key='plater_name']").set('value',title)
meta.find("plate/metadata[@key='filament_maps']").set('value','1 1 1 1')
data['Metadata/model_settings.config']=ET.tostring(meta,encoding='UTF-8',xml_declaration=True)
data['Metadata/project_settings.config']=json.dumps(p,ensure_ascii=False,indent=3).encode()
data['3D/3dmodel.model']=model.encode()
with zipfile.ZipFile('source.3mf','w',zipfile.ZIP_DEFLATED) as d:
 for n in z.namelist():
  if n.endswith('.png') or n=='_rels/.rels':continue
  d.writestr(n,data.get(n,z.read(n)))
 rel=ET.fromstring(z.read('_rels/.rels'))
 for e in list(rel):
  if '.png' in str(e.attrib):rel.remove(e)
 ET.register_namespace('',rel.tag.split('}')[0][1:]);d.writestr('_rels/.rels',ET.tostring(rel,xml_declaration=True,encoding='utf-8'))
