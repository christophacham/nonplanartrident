from pathlib import Path
import sys,csv,json
here=Path(__file__).resolve().parent
sys.path.insert(1,str(here.parent))
from harness60 import *
import numpy as np
def box(b):
 q=b.BoundingBox()
 return np.array([[q.xmin,q.ymin,q.zmin],[q.xmax,q.ymax,q.zmax]])
orig=harness60()
bodies={n.split()[0]:(n,c,s) for n,c,s in orig.cad}
bsrc=src.parent/'Bed wiring/24 Heated bed wiring.step'
bed=cq.Assembly.load(str(bsrc),importType='STEP')
tail=next(r.obj.moved(bed.loc*r.loc) for r in bed.children if 'Bay tail Heater L' in r.name)
print('tail',box(tail),flush=True)
def endpoints(s):
 return [[f.Center().toTuple(),f.normalAt().toTuple(),f.Area()] for f in s.Faces() if f.geomType()=='PLANE']
print('tail endpoints',endpoints(tail),flush=True)
fixed={}
for k in ['A32','Z2','Z3','Z4']:
 n,c,b=bodies[k]; print(k,'wire endpoints',endpoints(b),flush=True)
 if k=='A32':
  obstacle=tail
 else:
  x={'Z2':-358,'Z3':-195,'Z4':-32}[k];y=336.49 if k=='Z3' else 57.51
  sign=1 if k=='Z3' else -1
  obstacle=cq.Workplane().box(24,30,18).translate((x,y+15*sign,-553.27)).val()
 vol=b.intersect(obstacle)
 print(k,'volume',vol.Volume(),'limits',box(vol) if vol.Solids() else None,flush=True)
 if k=='A32':
  target=min(endpoints(tail),key=lambda e:np.linalg.norm(np.array(e[0])-np.array([-220.,351.,-560.])))
  origin=cq.Vector(*target[0]);axis=cq.Vector(*target[1])
  z=cq.Workplane(cq.Plane(origin=origin,normal=axis)).rect(12,12).extrude(-6).val()
  f=b.cut(z)
 else:
  f=b.cut(obstacle)
 print('fixed',k,f.isValid(),len(f.Solids()),f.intersect(obstacle).Volume(), f.distance(obstacle),flush=True)
 fixed[k]=(n,c,f)
model=cq.Assembly(name='Local trial - four endpoint trims')
for k,(n,c,f) in fixed.items():model.add(f,name=n,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
model.export(str(here/'Local trial - four endpoint trims.step'),write_pcurves=False)
