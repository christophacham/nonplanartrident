import numpy as np,pickle
for f in ['wire-motion/actual','full/newobs']:
 d=pickle.load(open('../.working-'+f+'.pkl','rb'))
 print(f,len(d))
 for k,(v,t) in d.items():
  if k.startswith(('fan','41_','cpap','servo','01 ','02 ','03 ','04 ')) or 'boot' in k.lower() or '12032' in k.lower():print(k[:45],np.r_[v.min(0),v.max(0)].round(2))
