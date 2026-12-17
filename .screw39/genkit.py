from pathlib import Path
import shutil
d=Path('../outputs/R2 250/Crossbow M3 option')
dest=d/'Source'
pieces=dest/'pieces';pieces.mkdir(exist_ok=True)
def take(f,a,b):
 s=Path(f+'.py').read_text();i=s.index(a);return s[i:s.index(b,i)]
for n in ['49','44','50']:shutil.copy2('../.study-crossbow/pieces/'+n+'.brep',pieces/(n+'.brep'))
shutil.copy2('../.working-cpap/31_35.brep',pieces/'35.brep')
v='../.work-Cfinish/v14';st='../.work-Cfinish/station';pr='../.work-Cfinish/prod'
r='''"""Rebuild the axial M3 option in a separate folder. Dimensions in mm."""
from pathlib import Path
from functools import lru_cache
from math import *
import numpy as np, cadquery as cq, trimesh as tm, csv, json
here=Path(__file__).resolve().parent
out=here/'Rebuilt'
out.mkdir(exist_ok=True)
delta=np.array([60.5,30.95,0])
def ref(k):return cq.Shape.importBrep(str(here/'pieces'/(k+'.brep')))
'''
r+=take(v,'X,Y,Z=',"name='36")
r+=take(v,'def box(','@lru_cache(None)')
r+=take(v,'def nut(','@lru_cache(None)')
r+=take(st,'def rc(','def helixpin')
r+=take(pr,'def shoulder_y(','def websection(')
r+=take('start39','gph=', 'def axes()')
for n in ['sideR','crown']:shutil.copy2(n+'.brep',pieces/(n+'.brep'))
r+=take('model','nx=33.95','if __name__')
r+=take('../.study-crossbow/references','def post():','def fixture(').replace('def post():','def postref():')
r+=Path('proto.py').read_text().split('import csv,json')[1].replace("S.read('31_35')","ref('35')")
r+=('L0='+Path('scene39.py').read_text().split('L0=')[1]).replace("refs.post()","postref()").replace("refs.ref(","ref(").replace("S.read('31_50').translate(tuple(delta))","ref('50')").replace('S.pivot','np.array([-9.986,-23.106,0.])').replace("here/'dims.json'","out/'dims.json'")
r=r.replace("str(here/'sideR.brep')","str(here/'pieces'/'sideR.brep')").replace("str(here/'crown.brep')","str(here/'pieces'/'crown.brep')")
(dest/'rebuild.py').write_text(r)
for n,lab in [('Fit','01 Fit coupon'),('Red','02 Slide'),('Graphite','03 Guide and bushings'),('Fine','Complete M3 alternative')]:
 shutil.copy2('Plate/'+n+'/check.3mf',d/('H2S - '+lab+'.3mf'))
for name in ['engage','press','edge']:shutil.copy2(name+'.csv',d/(name+'.csv'))
