from bounds import *
import trimesh as tm
d=load('.working-wire-motion/newhead')
for n,(v,f) in d.items():
 if (np.max(v[:,1])>25 and np.min(v[:,2])<37) or (n.startswith('35_')and int(n.split('_')[1])<5) or np.min(v[:,2])<2: print(n,bounds(v))
for v in ['33','34']:
 from pathlib import Path
 m=tm.load(next(Path('../outputs/R2 250').glob(v+' *.stl'))); print(v,m.bounds)
