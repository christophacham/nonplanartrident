from pathlib import Path
import json,zipfile,shutil,sys,os
dst=Path('../../outputs/R2 250/Industrial camera mounts')
cad=dst/'CAD';pr=dst/'Print';src=dst/'Source'
for k,place in [('C','Rear left'),('E','Front left'),('F','Front right'),('G','Rear right')]:
 for ex,t in [('stl',pr),('step',cad)]:shutil.copy2('r7/'+k+'.'+ex,t/(k+' - '+place+'.'+ex))
for file,name in [('72 IMX415 CEF.step','72 IMX415 CEF.step'),('G - right upright mockup.step','72G IMX415 - right cooler.step'),('Seat test.step','Seat test.step')]:
 shutil.copy2('r7/'+file,cad/name)
shutil.copy2('r7/Seat test.stl',pr/'Seat test.stl')
shutil.copy2('r7-slice/studio.3mf',pr/'H2S - C E F G.3mf')
shutil.copy2('gauge-slice/studio.3mf',pr/'H2S - Seat test.3mf')
shutil.copy2('../../.work-hybrid/node_modules/three/LICENSE',src/'Three.js license.txt')
for name in ['reference.py','arm.py','get.py','positions.py','start.py','fixtures.py','kit.py']:
 s=Path(name).read_text()
 if name=='fixtures.py':
  s=s[:s.index('def check(')]
 if name=='start.py':
  s=s[:s.index("if __name__")]
  s=s.replace('[-213,-258]','[-209,-260]').replace('[-85,-135]','[-70,-132]').replace('[-209,-259]','[-195,-263]').replace('[-90,-140]','[-72,-139]')
 if name=='arm.py':
  s=s.replace('from scipy.optimize import brentq','').replace('nominal 0.3 per side','nominal 0.35 mm per side')
  s=s.replace(' # central mount pad',' # Optional adjustments for a measured shoe, in millimetres.\n # The chamfer takes 0.50 mm off each side of this cutter at the seat.')
 (src/name).write_text(s)
shutil.copy2('../../outputs/R2 250/IMX415 CEF/Source/requirements.txt',src/'requirements.txt')
(src/'build.py').write_text('''"""Run with Python 3.12 and dependencies in requirements.txt. Requires DejaVu Sans Bold."""
from get import make
from kit import combine
from fixtures import *
def build():
 folder=Path(__file__).resolve().parent/'Generated'
 folder.mkdir(exist_ok=True)
 for k in 'CEFG':
  make(k,7,folder)
  assemble(folder,k)
 combine(folder)
 p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis('E')
 g=cq.Shape.importBrep(str(folder/'E.brep')).intersect(B(o+16*d,[74,42,70],0,x=d,n=Z))
 assert g.isValid() and len(g.Solids())==1
 g.exportStep(str(folder/'Seat test.step'))
 m=tm.Trimesh(*tess(g));m.vertices=(m.vertices-a)@np.stack([d,Z,s],1)
 m.apply_translation(-m.bounds[0]);m.export(str(folder/'Seat test.stl'))
 print('Generated arms and camera assemblies in',folder)
if __name__=='__main__': build()
''')
