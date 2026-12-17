from pathlib import Path
import sys
base=sys.argv[1];main=sys.argv.pop(2);sys.argv.append('-90')
src=Path('../.working-fascia/four.py').read_text().replace("['black','red']","[main,'fineaccent']").replace('../outputs/','../outputs/').replace('R2 250 - Slim front','R2 250 - Mesh and 5 inch Display 2').replace('np.deg2rad(42.5)','np.deg2rad(42.5)')
src=src.replace(' assert s.is_volume',''' s.vertices=s.vertices.astype(np.float32)
 s.merge_vertices()
 s.update_faces(s.nondegenerate_faces() & s.unique_faces())
 s.remove_unreferenced_vertices()
 print('cleaned',s.volume,len(s.faces),s.is_volume)
 assert s.is_volume''')
cfg='''
settings={'wall_generator':'classic','bridge_angle':'88','enable_support':'0','sparse_infill_density':'40%','sparse_infill_pattern':'gyroid','top_shell_layers':'5','bottom_shell_layers':'5','wall_loops':'4','layer_height':'0.2','initial_layer_print_height':'0.2','brim_type':'outer_only','brim_width':'6','brim_object_gap':'0.1'}
for k in ['initial_layer_infill_line_width','initial_layer_line_width','inner_wall_line_width','internal_solid_infill_line_width','line_width','outer_wall_line_width','sparse_infill_line_width','top_surface_line_width','skin_infill_line_width','skeleton_infill_line_width']:settings[k]='0.4'
d.update(settings)
d['different_settings_to_system'][0]+=';'+';'.join(settings.keys())
'''
exec(src.replace('if len(sys.argv)>3:',cfg+'\nif len(sys.argv)>3:'))
