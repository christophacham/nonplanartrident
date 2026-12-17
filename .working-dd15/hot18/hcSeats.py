from get import *
from concurrent.futures import ThreadPoolExecutor
import trimesh as tm, numpy as np
def read(k):
 base=Path(k).name.split('_Mount')[0]
 t=f'heatcore/{base}.stl'
 try:
  f('VoronDesign/voron-downdraft',k,t)
  m=tm.load(t)
  print('dim',base, np.round(m.extents,3),m.bounds[0].round(3),m.bounds[1].round(3),round(abs(m.volume)),flush=True)
 except Exception as e:print('error',base,e)
with ThreadPoolExecutor(5) as w:list(w.map(read,[a['path'] for a in json.load(open("VoronDesign-voron-downdraft.json"))['tree'] if '/Hotend_Mounts/' in a['path'] and a['path'].endswith('stl')]))
