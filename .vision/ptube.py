exec(open('mvcheck.py').read().split('with open(out')[0].replace('inner.pkl','p73.pkl'))
from pathlib import Path
out=Path('../outputs/R2 250/Rear camera 73')
with open(out/'Moving hoses.csv','w')as f:
 w=csv.writer(f);w.writerow(['X','Y','CPAP mm','lead mm','PTFE mm','clip mm','closest part'])
 d=np.load(root/'raster3.npz');best=[(100,'limit',0)]*4
 for x,xy in zip(d['x'],d['xy']):
  cp=poles(x,xy);p=M@cp
  centers,rots=clipFrames(p,cp,x)
  z=[tree.gap(a,r,30)for a,r in zip([*p,centers],[10.5,3.5,2.5,21])]
  best=[min(a,b)for a,b in zip(best,z)]
  w.writerow([*xy,*[round(t[0],3)for t in z],min(z)[1]])
 print(len(d['x']),best,flush=True)
