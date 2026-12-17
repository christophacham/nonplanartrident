from pathlib import Path
import trimesh as tr, numpy as np, json,zipfile
folder=Path('clip');folder.mkdir(exist_ok=True)
name='R2 - rear umbilical clip'
m=tr.load('Rear cable clip - four-wall lift.stl')
assert m.is_volume and m.body_count==1
t=[(m,'Rear cable clip - 8.5 mm offset',170,160)]
src=Path('../../../.working-fascia/build/flushprint.py').read_text()
src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/','../../../.working-fascia/build/rimpack/').replace(" objs=''"," d['sparse_infill_density']='0%'\n d['wall_loops']='4'\n d['different_settings_to_system'][0]+=';sparse_infill_density;wall_loops'\n objs=''")
exec(src)
