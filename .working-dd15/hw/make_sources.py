from pathlib import Path
import numpy as np, os, re,sys, shutil
d=Path(os.environ['TARGET'])/'scripts/hardware'
for k in 'BH':
 f=np.load('../flow20/B'+k+'/mesh.npz')
 np.savez_compressed(d/(k+'.npz'),**{a:f[a] for a in ['x','y','z','fluid']})
sys.path.insert(0,'air')
from results import table
rates=table('air/slots',False)
np.savetxt(d/'outlets.csv',rates[:,[0,3,5,6]],fmt=['%d','%.8g','%.12g','%.8g'],delimiter=',',header='slot,exit_mm2,litres_per_second,average_m_s',comments='')
s=Path('air/external.py').read_text()
s='''"""Build a matched level-bed case for a 10 mm tall test block in OpenFOAM v1912.

Choose B0, B1, H0 or H1. Run from a scratch folder. Dimensions are mm until
polyMesh export. The two NPZ files describe the mounted tool fluid volumes.
"""
import argparse
from pathlib import Path
import numpy as np
import scipy.ndimage as ndi

def mid(v):
    return (v[1:]+v[:-1])/2

root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("name",choices=("B0","B1","H0","H1"))
parser.add_argument("--outlets",type=Path,default=root/"outlets.csv")
args=parser.parse_args()
name=args.name
if Path(name).exists():
    parser.error(f"{name} already exists. Use an empty working directory.")
which=name[0]
on=name[1]=='1'
d=np.load(root/(which+'.npz'))
'''+s[s.index('x0,y0,z0='):]
s=s.replace("table('slots',False)[:,5]*1e3", "np.loadtxt(args.outlets,delimiter=',',skiprows=1)[:,2]*1e3").replace('def tilt(*a):return 0','').replace('p[:,:,:,2]+=tilt(*np.moveaxis(p,-1,0))','').replace('tilt=args.tilt,pitch=args.pitch','tilt=0,pitch=0').replace('pressure=args.pressure;steps=args.steps;scheme=args.scheme',"""pressure=60
steps=240
scheme='upwind'""").replace("'limited 0.5' if args.tilt else 'uncorrected'","'uncorrected'").replace("assert abs((v*", "assert abs((v*")
s=s.replace('for axis in range(3):','# Order interior faces by owner, then neighbour. The remaining faces belong to patches.\nfor axis in range(3):')
s=s.replace('def jets(sign):','# Spread each slot flow across intersecting grid faces. Mirror the opposite housing.\ndef jets(sign):')
(d/'block.py').write_text(s)
s=Path('air/flow.py').read_text()
st=Path('air/twin.py').read_text()
s='''"""Generate 12 independent R2 outlet passages at the assumed 60 Pa pressure."""
import numpy as np
from pathlib import Path
from math import pi
from scipy.interpolate import PchipInterpolator

# R2 sections (height, expansion fraction, divider thickness, bend correction) and rail offsets in mm.
st = np.array('''+re.search('^stations=(.*)',st,re.M)[1]+')\noffset='+re.search('^offset=(.*)',st,re.M)[1]+'\n'+s[s.index('def points('):s.index("if __name__==")]+'''if __name__=='__main__':
  Path('slots').mkdir()
  for j in range(12):
    make(j,1,'slots',60,350)
'''
(d/'channels.py').write_text(s)
