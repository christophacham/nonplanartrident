from fit import *
from scipy.spatial import cKDTree
from id72.positions import setup,axes
w=np.load('wire2.npy');w=w[(w[:,0]<-310)&(w[:,1]<320)&(w[:,2]>-95)]
q=w[(w[:,1]<80)];print(q.min(0),q.max(0))
for k in 'CEFG':
 p,r=axes(k);fl=setup[k][-1];F=np.array([2.8,1.575])/fl
 for j in 'LFR':
  l=np.array([pos(j,x,y,.41)for x,y in json.load(open('pcb.json'))['270']['LED']])
  if j=='L':l+=np.array([23,0,101])
  v=(l-p)@r;pr=v[:,:2]/-v[:,2:]/F
  sel=(abs(pr)<1).all(1)
  if sel.any():print(k,j,'visible',l[sel][:,[0,1]].round(1),pr[sel,1].round(3))
