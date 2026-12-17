import numpy as np,os
from scipy.interpolate import BSpline
from pathlib import Path
base=Path(os.environ['ROOT'])/'.working-cpap'
def scene(a):
 return np.stack([a[...,0]+195,a[...,2]+300,195-a[...,1]],axis=-1)
def interp(a,count):
 d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))]
 return np.array([np.interp(np.linspace(0,d[-1],count),d,c) for c in a.T]).T
out=[]
for file,tail in [('motion496','hose'),('bundled','cable')]:
 data=np.load(base/(file+'.npz')); ctrl=data['ctrl']
 n=ctrl.shape[1];s=BSpline(np.r_[np.zeros(3),np.arange(n-2),np.full(3,n-3)],np.eye(n),3)
 points=s(np.linspace(0,n-3,501))@ctrl
 fixed=np.load(base/(tail+'.npy'))
 ix=np.argmin(abs(fixed[:,2]+160))
 a=np.concatenate([np.stack([interp(p,65) for p in points]),interp(fixed[ix:],65)[None]])
 print(file, a[60,[0,64]],fixed[ix],np.linalg.norm(np.diff(a[60],axis=0),axis=1).sum())
 out.append(scene(a))
np.round(np.stack(out),3).astype('<f4').tofile(Path(os.environ['WEB'])/'public/hardware/loom.bin')
