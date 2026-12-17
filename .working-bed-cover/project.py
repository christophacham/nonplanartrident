from pathlib import Path
import os,sys,numpy as np,trimesh as tr,zipfile,json
folder=Path("plate");folder.mkdir(exist_ok=True)
out=Path(os.environ['OUT'])
name="Trident 250 - Inside bed cable cover"
p=[(170,79),(170,178),(91,259),(169,259),(241,259)]
t=[(tr.load(f),f.stem,*pos) for f,pos in zip(sorted((out/'Print STLs').glob('*.stl')),p)]
def edit(d):
 print('before',d['printer_settings_id'],d['printable_area'],d['layer_height'],d['filament_type'])
 opts={'enable_prime_tower':'0','brim_type':'outer_only','brim_width':'6','brim_object_gap':'0.12','wall_loops':'4','top_shell_layers':'6','bottom_shell_layers':'6','sparse_infill_density':'26%','sparse_infill_pattern':'gyroid','enable_support':'0','layer_height':'0.2','initial_layer_print_height':'0.2','print_sequence':'by layer'}
 for k,v in opts.items():d[k]=v
 d['different_settings_to_system'][0]+=';'+';'.join(opts)
if __name__=='__main__':
 src=Path('../.working-fascia/build/flushprint.py').read_text()
 src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/H2S - curved front.3mf','../outputs/R2 250/Four-wall truss arms/H2S - four-wall truss arms.3mf')
 exec(src.replace(" objs=''"," edit(d)\n objs=''"))
