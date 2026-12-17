from pathlib import Path
import trimesh as tr, json,sys,zipfile,numpy as np
from flushside import orient,cleanmesh
side=sys.argv[1];name='Trident R2 250 - '+side+' skirt'
folder=Path('flushplate'+side)
folder.mkdir(exist_ok=True)
m=orient(tr.load(sys.argv[2]+'.stl'),2 if side=='Left' else 3)
m=cleanmesh(m)
print(m.extents,m.is_volume,m.volume)
m.export('flankpack/'+side+' skirt.stl')
m=tr.load('flankpack/'+side+' skirt.stl')
assert m.is_volume
t=[(m,side+' skirt',170,160)]
if side=='Right':
 for idx,xy in enumerate([(49,251),(291,69)]):
  t.append((tr.load('flankpack/Right fan spacer - print two.stl'),'Right spacer '+str(idx+1),*xy))
with zipfile.ZipFile('rimpack/H2S - curved front.3mf') as z:
 d=json.loads(z.read('Metadata/project_settings.config'))
 d['enable_prime_tower']='0'
 d['brim_width']='4'
 d['brim_type']='outer_only'
 d['different_settings_to_system'][0]+=';enable_prime_tower;brim_width;brim_type'
 objs='';items='';config='';mapping='';assemble=''
 for idx,(obj,part,x,y) in enumerate(t,1):
  shift=obj.bounds.mean(axis=0);obj.apply_translation(-shift)
  a=''.join('<vertex x="%.8f" y="%.8f" z="%.8f"/>\n'%tuple(k) for k in obj.vertices)
  b=''.join('<triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(k) for k in obj.faces)
  pos=f'1 0 0 0 1 0 0 0 1 {x} {y} {obj.extents[2]/2:.8f}'
  objs+=f'<object id="{idx}" type="model" name="{part}"><mesh><vertices>{a}</vertices><triangles>{b}</triangles></mesh></object>\n'
  items+=f'<item objectid="{idx}" transform="{pos}"/>'
  config+=f'<object id="{idx}"><metadata key="name" value="{part}"/><metadata key="extruder" value="1"/><metadata face_count="{len(obj.faces)}"/><part id="{idx}" subtype="normal_part"><metadata key="name" value="{part}"/><metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/><metadata key="extruder" value="1"/><mesh_stat face_count="{len(obj.faces)}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/></part></object>'
  mapping+=f'<model_instance><metadata key="object_id" value="{idx}"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="{100+idx}"/></model_instance>'
  assemble+=f'<assemble_item object_id="{idx}" instance_id="0" transform="{pos}" offset="0 0 0"/>'
 model=f'''<?xml version="1.0" encoding="UTF-8"?>
<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021">
<metadata name="Application">BambuStudio-02.09.02.65</metadata><metadata name="Title">{name}</metadata><metadata name="BambuStudio:3mfVersion">1</metadata>
<resources>{objs}</resources><build>{items}</build></model>'''
 conf=f'''<?xml version="1.0" encoding="UTF-8"?><config>{config}<plate><metadata key="plater_id" value="1"/><metadata key="plater_name" value="{name}"/><metadata key="locked" value="false"/><metadata key="filament_map_mode" value="Auto For Flush"/><metadata key="filament_maps" value="1 1 1 1"/>{mapping}</plate><assemble>{assemble}</assemble></config>'''
 with zipfile.ZipFile(folder/'front.3mf','w',zipfile.ZIP_DEFLATED) as out:
  out.writestr('[Content_Types].xml',z.read('[Content_Types].xml'))
  out.writestr('_rels/.rels',z.read('_rels/.rels').split(b'\n <Relationship Target="/Metadata')[0]+b'\n</Relationships>')
  out.writestr('3D/3dmodel.model',model)
  out.writestr('Metadata/model_settings.config',conf)
  out.writestr('Metadata/project_settings.config',json.dumps(d,indent=2))
