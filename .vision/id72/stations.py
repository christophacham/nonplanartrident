from pathlib import Path
import numpy as np
import cadquery as cq
import shutil
def load(f):return cq.importers.importStep(str(f)).solids().vals()
def stats(s):return [s.Volume(),*s.Center().toTuple()]
a=load('r7/72 IMX415 CEF.step')
b=load('r7/G - right upright mockup.step')
for j,(k,label) in enumerate(zip('CEFG',['rear left','front left','front right','right cooler'])):
 p=Path('organized')/('72%s IMX415 - %s.step'%(k,label))
 shutil.copy2('r7/'+(k+' mounted.step' if k!='G' else 'G - right upright mockup.step'),p)
 new=load(p);previous=a[36*j:36*j+36]if k!='G'else b
 assert len(new)==36 and all(x.isValid()for x in new)
 err=np.abs(np.array(list(map(stats,previous)))-np.array(list(map(stats,new)))).max(0)
 print(p,len(new),err,flush=True)
 assert max(err)<1.e-5
