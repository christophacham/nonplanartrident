from pathlib import Path
import numpy as np,sys,os
sys.path.append('../.working-loom')
from harness import *
import upper,headscan,scan
def exact(p,b):return p
headscan.polyline=exact;scan.polyline=exact
os.chdir('../.working-loom')
from finalize import revised
revised()
os.chdir('../.working-wire-motion')
offset=np.array([-195.004,153.251,-204.809])
q={};q2={}
for code,r in R.items():
 if code[0] not in 'HM' or '0'!=code[1] or code[:3]=='M05':continue
 print(code,r['label'],'diam',r['diameter'],'length',round(r['length'],1),'min radius',round(r['radius'],3),flush=True)
 typ=headscan if code[0]=='H' else scan
 p=r['points']-(offset if code[0]=='H' else 0)
 d=r['diameter'];b=0
 c=q if code[0]=='H' else q2
 typ.distances(p,d,b,tol=.12,extras=c)
 c[code]=typ.cable(p,d,b)
