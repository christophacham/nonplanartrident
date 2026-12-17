from pathlib import Path
import trimesh as tr,sys,numpy as np,zipfile,json
def edit(conf,wall_count=4,layers=5,infill=0):
 updates=dict(wall_loops=str(wall_count),top_shell_layers=str(layers),bottom_shell_layers=str(layers),sparse_infill_density=str(infill)+'%')
 conf.update(updates)
 conf['different_settings_to_system'][0]+=';'+';'.join(updates)
def plate(side,walls=4,layers=5,fill=0,label=None):
 folder=Path('slice'+(label or side))
 folder.mkdir(exist_ok=True)
 name='Trident R2 - '+(label or side)
 t=[]
 for k,desc in enumerate(['Front left','Front right','Rear']):
  m=tr.load(side+str(k)+'.stl')
  assert m.is_volume
  t.append((m,desc+' arm',170,[86,157,232][k]))
 src=Path('../../.working-fascia/build/flushprint.py').read_text()
 src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/','../../.working-fascia/build/rimpack/').replace(" objs=''"," edit(d,walls,layers,fill)\n objs=''")
 exec(src)
if __name__=='__main__':
 a=sys.argv[1].split(':')
 plate(a[0],*map(int,a[1:4]),label=sys.argv[1].replace(':','_'))
