import json, zipfile, trimesh as tr, numpy as np, sys
from pathlib import Path
trial=sys.argv[1]
folder=Path(trial)
folder.mkdir(exist_ok=True)
a=float(sys.argv[2])
m=[tr.load(x+'.stl') for x in ['black','red']]
from cadquery import Shape,Compound
main=Shape.importBrep("black.brep")
reds=Shape.importBrep("red.brep").Solids()
extra=reds.pop()
assert extra.BoundingBox().ymin < -41 and extra.BoundingBox().ymin>-44
for j,q in enumerate([main.fuse(extra).clean(),Compound.makeCompound(reds)]):
 q.exportStl("opt"+str(j)+".stl",tolerance=.03,angularTolerance=.13)
 m[j]=tr.load("opt"+str(j)+".stl")
T=tr.transformations.euler_matrix(np.deg2rad(a),0,np.deg2rad(42.5))
for s in m: s.apply_transform(T)
ext=tr.util.concatenate(m)
center=ext.bounds.mean(axis=0)
print(trial,ext.extents)
for s in m:
 s.apply_translation(-center)
 assert s.is_volume
z=zipfile.ZipFile('../outputs/H2S deck - M3/Deck M3 - H2S.3mf')
d=json.loads(z.read("Metadata/project_settings.config"))
for k,v in []:
 if isinstance(v,list) and len(v) in (4,8,12,16,32) and k not in ('printable_area','wrapping_exclude_area'):
  n=len(v)//4
  d[k]=v[:n]+v[2*n:3*n]
d['different_settings_to_system']=[d['different_settings_to_system'][j] for j in range(6)]
d['different_settings_to_system'][0]+=';enable_prime_tower;support_threshold_angle;brim_width;support_on_build_plate_only'
d['filament_colour']=d['filament_multi_colour']=['#323232','#FFFFFF','#F00000','#161616']
d['flush_volumes_matrix'][2]='540';d['flush_volumes_matrix'][8]='300'
d['wipe_tower_x']=['32'];d['wipe_tower_y']=['228']
d['enable_prime_tower']='1'
d['brim_width']='6';d['support_threshold_angle']='37';d['support_on_build_plate_only']='0'
d['support_filament']='1';d['support_interface_filament']='1'
if len(sys.argv)>3:
 d.update(json.loads(sys.argv[3]))
name='R2 250 - Slim front'
names=['Main - black','Accent - red']
def mesh(i,s):
 a=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>\n'%tuple(k) for k in s.vertices)
 b=''.join('<triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(k) for k in s.faces)
 return f'<object id="{i}" name="{names[i-1]}" type="model"><mesh><vertices>{a}</vertices><triangles>{b}</triangles></mesh></object>\n'
objects=''.join(mesh(i,s) for i,s in enumerate(m,1))
shift=f'1 0 0 0 1 0 0 0 1 170 160 {ext.extents[2]/2:.7f}'
model=f'''<?xml version="1.0" encoding="UTF-8"?>
<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021">
<metadata name="Application">BambuStudio-02.09.01.70</metadata>
<metadata name="Title">{name}</metadata>
<metadata name="BambuStudio:3mfVersion">1</metadata>
<resources>
{objects}
<object id="3" name="{name}" type="model"><components><component objectid="1"/><component objectid="2"/></components></object>
</resources><build><item objectid="3" transform="{shift}"/></build></model>'''
parts=''.join(f'''<part id="{i}" subtype="normal_part">
<metadata key="name" value="{names[i-1]}"/>
<metadata key="extruder" value="{1 if i==1 else 3}"/>
<metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>
<mesh_stat face_count="{len(s.faces)}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/></part>''' for i,s in enumerate(m,1))
config=f'''<?xml version="1.0" encoding="UTF-8"?>
<config><object id="3">
<metadata key="name" value="{name}"/><metadata key="extruder" value="1"/>
{parts}</object>
<plate><metadata key="plater_id" value="1"/><metadata key="plater_name" value="{name}"/><metadata key="locked" value="false"/>
<metadata key="filament_map_mode" value="Auto For Flush"/><metadata key="filament_maps" value="1 1 1 1"/><metadata key="filament_volume_maps" value="0 0 0 0"/>
<model_instance><metadata key="object_id" value="3"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="101"/></model_instance></plate>
<assemble><assemble_item object_id="3" instance_id="0" transform="{shift}" offset="0 0 0"/></assemble></config>'''
with zipfile.ZipFile(folder/'front.3mf','w',zipfile.ZIP_DEFLATED) as out:
 out.writestr('[Content_Types].xml',z.read('[Content_Types].xml'))
 out.writestr('_rels/.rels',z.read('_rels/.rels').split(b'\n <Relationship Target="/Metadata')[0]+b'\n</Relationships>')
 out.writestr('3D/3dmodel.model',model)
 out.writestr('Metadata/model_settings.config',config)
 out.writestr('Metadata/project_settings.config',json.dumps(d,indent=2))
