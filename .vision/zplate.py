from pathlib import Path
import trimesh as tr,os,sys,numpy as np,json,zipfile
path=Path('../outputs/R2 250/ZEMNIO CEF/Print')
sample=sys.argv[1]=='sample';folder=Path('z'+sys.argv[1]);folder.mkdir(exist_ok=True)
name='ZEMNIO - '+('Socket sample' if sample else 'CEF mounts')
def get(n,x,y):
 f=next(path.glob(n+'*.stl'));return (tr.load(f),f.stem.split(' - ')[0],x,y)
t=[get('Fit',148,155),get('Retainer',193,155)] if sample else [get('C -',168,103),get('E -',128,166),get('F -',212,166)]+[get('Retainer',x,222)for x in (121,170,219)]
def edit(d):
 print('before',d['printer_settings_id'],d['printable_area'],d['layer_height'],d['filament_type'])
 opts={'enable_prime_tower':'0','brim_type':'outer_only','brim_width':'4','brim_object_gap':'0.12','wall_loops':'4','top_shell_layers':'6','bottom_shell_layers':'6','sparse_infill_density':'30%','sparse_infill_pattern':'gyroid','enable_support':'0' if sample else '1','support_type':'normal(auto)','support_on_build_plate_only':'1','support_threshold_angle':'35','layer_height':'0.16','initial_layer_print_height':'0.2','print_sequence':'by layer'}
 for k,v in opts.items():d[k]=v
 d['different_settings_to_system'][0]+=';'+';'.join(opts)
src=Path('../.working-fascia/build/flushprint.py').read_text()
src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/H2S - curved front.3mf','../outputs/R2 250/Four-wall truss arms/H2S - four-wall truss arms.3mf')
exec(src.replace(" objs=''"," edit(d)\n objs=''"))
