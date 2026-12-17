from sceneP import *
from functools import lru_cache
from scipy.interpolate import BSpline
import subprocess,time
tmp=here/'playback'
if __name__=='__main__':
 print('ref loaded')
 for (k,c),v in ref.items():
  if k=='Head':print(k,c,len(v.faces),v.bounds.ravel().round(2))
 print('origin',S.origin,'delta',delta,'offset',offset)
 print('center',np.array(offset)+delta)
 for name in ('motion496','bundled'):
  f=np.load(name+'.npz')['ctrl'].reshape(11,11,-1,3)
  print(name,f[0,0][:5],f[0,0][-1])
