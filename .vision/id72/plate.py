from pathlib import Path
import trimesh as tr,os,sys,numpy as np,json,zipfile
path=Path(sys.argv[1])
folder=Path(sys.argv[1]+'-slice');folder.mkdir(exist_ok=True)
name='R2 250 - four IMX415 mounts'
def get(n,x,y):
 f=path/(n+'.stl')
 return (tr.load(f),n+'   '+{'C':'Rear left','E':'Front left','F':'Front right','G':'Rear right'}[n],x,y)
t=[get('E',90,81),get('F',253,87),get('C',99,222),get('G',239,218)]
def edit(d):
 print('before',d['printer_settings_id'],d['printable_area'],d['layer_height'],d['filament_type'])
 opts={'enable_prime_tower':'0','brim_type':'no_brim','brim_width':'0','brim_object_gap':'0.12','wall_loops':'5','top_shell_layers':'6','bottom_shell_layers':'6','sparse_infill_density':'35%','sparse_infill_pattern':'gyroid','enable_support':'0','layer_height':'0.16','initial_layer_print_height':'0.2','print_sequence':'by layer'}
 for k,v in opts.items():d[k]=v
 d['different_settings_to_system'][0]+=';'+';'.join(opts)
src=Path('../../.working-fascia/build/flushprint.py').read_text()
src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/H2S - curved front.3mf','../../outputs/R2 250/Four-wall truss arms/H2S - four-wall truss arms.3mf')
exec(src.replace(" objs=''"," edit(d)\n objs=''"))
