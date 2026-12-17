from examine import *
from route import clip
import zipfile
d=out/'Fit parts'
d.mkdir(exist_ok=True)
for k,(s,c,loc) in getParts('35','37','42').items():
 if not any(w in k for w in ['cassette','riser','fork','Rear loom clip','gasket','foam seal','Dual saddle 1']):continue
 if k=='Dual saddle 1':
  k='Cable and hose clip - 4 positions'
  s=clip()
 m=mesh(s)
 m.apply_translation(-m.bounds[0])
 m.export(d/(k+'.stl'))
 t=tm.load(d/(k+'.stl'))
 print(k,len(t.faces),t.is_volume,t.is_watertight,t.body_count)
