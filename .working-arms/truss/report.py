from pathlib import Path
import numpy as np,json,csv,re
a=Path('kitM')
def data(name,k,size=1.9,power=1.5):
 s=np.load(f'energy{name}{k}_{size}_{power}.npz')
 return np.r_[s['scores'],s['stress']]
variants=['V','B','D','E','F','G','H','I','J','K','L','M_pkg']
names=['Previous CAD uniform 4 walls','Tapered shell','Chord and tower braces','Widened track','Radial cells','Broader mount','Four transverse webs','Stepped internal cells','Recess study','Pitched screw roofs','Steep screw roofs','Final open screw roofs']
with (a/'Design comparison.csv').open('w') as stream:
 w=csv.writer(stream);w.writerow(['Candidate','Design','Arm','Set mass g','Supports','Plate warning','Relative compliance at level','Vertical +28','Vertical -11','Lateral +28','Opposed +28','Relative stress P99.5 level','Vertical +28','Vertical -11','Lateral +28','Opposed +28'])
 for i,(tag,label) in enumerate(zip(variants,names)):
  t=Path('checkM' if tag=='M_pkg' else 'slice'+tag)
  j=json.loads((t/'result.json').read_text())
  if 'sliced_plates' in j:
   z=j['sliced_plates'][0]
   m=z['filaments'][0]['total_used_g']
   assert j['wall_loops']==4 and j['sparse_infill_density']==0 and z['times']['support_toolpath_time']==0
  else:
   raw=Path(tag+'.log').read_text()
   m=float(re.search(r'"total_used_g": ([0-9.]+)',raw)[1])
   z=dict(warning_message='floating cantilever' in raw)
   assert '"support_toolpath_time": 0' in raw and '"sparse_infill_density": 0' in raw
  for k in (0,2):
   v=data(tag,k)/data('V',k)
   w.writerow([i,label,['Front','','Rear'][k],round(m,2),'Off',bool(z['warning_message']),*np.round(v,4)])
   print(tag,k,round(m,1),np.round(v[[1,3,4,6]],3))
with (a/'Optimization history.csv').open('w') as stream:
 w=csv.writer(stream);w.writerow(['Arm','Step','Level','Inward','Lateral','Opposed','Weighted compliance'])
 for k in range(2):
  d=np.load(f'topology{k}.npz')
  for i,v in enumerate(d['ratios']):w.writerow([['Front','Rear'][k],i+1,*np.round(v,6),round(v@[.2,.38,.16,.26],6)])
