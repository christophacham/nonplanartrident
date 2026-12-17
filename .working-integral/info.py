from pathlib import Path
import sys,os
home=Path.cwd()
base=home.parent/'.working-cpap'
sys.path.append(str(base))
from parts import *
from plots import *
from examine import base as bm
target=home.parent/'outputs/R2 250/Integrated CPAP'
os.chdir(base)
d=bm()
def section():
 fig,ax=plt.subplots(3,4,figsize=(14,11))
 for k,z in enumerate([15,19.44,25,34,48,63,71,76,81,85,91,99]):
  a=ax.flat[k]
  for key,m in d.items():
   if key in ('H53','H58','H59'):continue
   if m.bounds[1,2]<z or m.bounds[0,2]>z:continue
   col=('#b6bfcd' if key.startswith('duct') else '#ee3322' if key in ['C0','H50'] else '#184488' if key in ['H26','H56'] else '#0b141b')
   slice(a,m,2,z,0,1,col)
  sty(a,(-42,42,-33,35));a.set_title(str(z))
 plt.tight_layout();plt.savefig(home/'planes.png',dpi=102)
 fig,ax=plt.subplots(2,3,figsize=(12,8))
 for k,x in enumerate([14,16.135,18,21.5,24,27]):
  a=ax.flat[k]
  for key,m in d.items():
   if key in ('H53','H58','H59'):continue
   if m.bounds[1,0]<x or m.bounds[0,0]>x:continue
   col=('#8490a2' if key.startswith('duct') else '#ee3322' if key in ['C0','H50'] else '#184488' if key in ['H26','H56'] else '#0b141b')
   slice(a,m,0,x,1,2,col)
  sty(a,(-34,30,8,94));a.set_title(str(x))
 plt.tight_layout();plt.savefig(home/'mount.png',dpi=102)
if __name__=='__main__':section()
