from pathlib import Path
import os,zipfile,json,trimesh as tr
dest=Path(__file__).resolve().parents[1]
root=dest.parent
folder=Path(os.environ['WORK'])/'plate2'
folder.mkdir(exist_ok=True)
name='Hybrid V2 - one cold fit'
files=[('01 Arm FL',170,185),('04 Seat x3',145,130),('05 Top clamp x3',196,130)]
t=[(tr.load_mesh(dest/'Fit parts'/(n+'.stl')),n.replace(' x3',''),x,y)for n,x,y in files]
with zipfile.ZipFile(root/'WAGO 413/H2S - WAGO 3x 221-413.3mf') as z:
 d=json.loads(z.read('Metadata/project_settings.config'))
 d['enable_prime_tower']='0'
 d['brim_width']='4'
 d['brim_type']='outer_only'
 d['different_settings_to_system'][0]+=';enable_prime_tower;brim_width;brim_type'
 for k in ('machine_start_gcode','machine_end_gcode'):
  d[k]=''.join(r for r in d[k].splitlines(keepends=True) if not r.lstrip().startswith("M1006"))
 assert 'M1006' not in json.dumps(d)
 d.update(detect_floating_vertical_shell='0',wall_loops='4',sparse_infill_density='30%',sparse_infill_pattern='gyroid',enable_support='0',layer_height='0.16',initial_layer_print_height='0.2',top_shell_layers='6',bottom_shell_layers='6')
 d['different_settings_to_system'][0]+=';detect_floating_vertical_shell;wall_loops;sparse_infill_density;sparse_infill_pattern;enable_support;layer_height;initial_layer_print_height;top_shell_layers;bottom_shell_layers'
 print(d['printer_settings_id'],d['filament_type'], d['layer_height'])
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
