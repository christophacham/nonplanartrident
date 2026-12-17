from pathlib import Path
import numpy as np,trimesh as tr,zipfile,json,sys
plate=sys.argv[1]
folder=Path(plate);folder.mkdir(exist_ok=True)
outdir=Path('../outputs/R2 250/Crossbow M3 option')
name='Crossbow M3 option - '+plate
files=sorted((outdir/'Parts').glob('*.stl'))
hardware=[(2,201,180),(2,221,180)]+[(3,201+20*i,202+18*j)for i in range(2)for j in range(2)]
if plate=='Fit':jobs=[(4,140,154),(5,190,154),(2,139,183),(3,174,183),(3,194,183)]
elif plate=='Red':jobs=[(1,160,155)]
elif plate=='Graphite':jobs=[(0,129,158)]+hardware
elif plate=='Fine':jobs=[(0,122,158),(1,207,117)]+hardware
t=[]
for i,x,y in jobs:
 f=files[i];m=tr.load(f)
 if i in (0,1,4):m.apply_transform(tr.transformations.rotation_matrix(np.pi/2,[0,0,1]))
 t.append((m,f.stem,x,y))
def edit(d):
 print(d['printer_settings_id'],d['nozzle_diameter'],d['filament_type'])
 opts={'enable_prime_tower':'0','brim_type':'outer_only','brim_width':'3','brim_object_gap':'0.12','wall_loops':'5','top_shell_layers':'5','bottom_shell_layers':'5','sparse_infill_density':'35%','sparse_infill_pattern':'gyroid','enable_support':'1' if plate in ('Dock','Detail','Turn','Fine','Solid','Graphite','Red') else '0','support_type':'normal(auto)','support_on_build_plate_only':'0','support_threshold_angle':'42','layer_height':('0.16' if plate in ('Fit','Fine','Detail','Graphite','Red') else '0.2'),'initial_layer_print_height':'0.2','print_sequence':'by layer'}
 if plate=='Solid':opts.update({'wall_generator':'classic','internal_solid_infill_pattern':'rectilinear'})
 for k,v in opts.items():d[k]=v
 d['different_settings_to_system'][0]+=';'+';'.join(opts)
with zipfile.ZipFile('../outputs/R2 250/Four-wall truss arms/H2S - four-wall truss arms.3mf') as z:
 d=json.loads(z.read('Metadata/project_settings.config'))
 d['enable_prime_tower']='0'
 d['brim_width']='4'
 d['brim_type']='outer_only'
 d['different_settings_to_system'][0]+=';enable_prime_tower;brim_width;brim_type'
 edit(d)
 for field in ['machine_start_gcode','machine_end_gcode']:d[field]=''.join(line for line in d[field].splitlines(keepends=True) if not line.strip().startswith('M1006'))
 if plate=='Red':d['filament_colour'][0]='#CB202B'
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
