from deck import *
import pickle
h=pickle.load(open('../.working-wire-motion/actual.pkl','rb'))
for k,(v,f) in h.items():
 if 'Cable Frame Anchor' in k or 'HFSB5' in k and v[:,2].min()<-494 and v[:,2].max()>-290 or 'Rear deck support' in k or k.startswith(('41_','cpap10','cpap11')):
  print(k[:32],np.round(np.r_[v.min(0),v.max(0)],1))
  if 'Cable Frame Anchor' in k:tr.Trimesh(v,f).export('an'+k.split(' ')[0]+'.stl')
