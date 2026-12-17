from pathlib import Path
import numpy as np,trimesh as tm
def fetch(i):
 path=list(Path.home().joinpath('Downloads').glob(f'42 CPAP - hose and umbilical - {i:02d} *.glb'))[-1]
 s=tm.load_scene(path).to_mesh();s.apply_scale(1000.)
 return s
if __name__=='__main__':
 for i in (2,11):
  m=fetch(i);print(i,m.bounds, m.volume,len(m.faces))
  v=m.vertices[m.vertices[:,2]<-402]
  print(v.min(axis=0),v.max(axis=0))
